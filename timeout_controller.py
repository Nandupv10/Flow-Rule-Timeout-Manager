from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

class TimeoutController(object):

    def __init__(self, connection):
        self.connection = connection
        connection.addListeners(self)

    # Handle incoming packets
    def _handle_PacketIn(self, event):
        packet = event.parsed

        # Create flow rule
        msg = of.ofp_flow_mod()
        msg.match = of.ofp_match.from_packet(packet)

        # Action: Flood packet
        msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))

        # Timeout settings
        msg.idle_timeout = 10   # expires if idle for 10 sec
        msg.hard_timeout = 30   # expires after 30 sec

        # Notify controller when flow is removed
        msg.flags = of.OFPFF_SEND_FLOW_REM

        # Send current packet immediately
        msg.data = event.ofp

        # Send flow rule to switch
        self.connection.send(msg)

        log.info("Flow installed with timeout!")

    # Handle flow expiration
    def _handle_FlowRemoved(self, event):
        log.info("Flow expired due to timeout!")

# Start controller
def launch():
    def start_switch(event):
        log.info("Controlling %s" % (event.connection,))
        TimeoutController(event.connection)

    core.openflow.addListenerByName("ConnectionUp", start_switch)
