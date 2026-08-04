from app.core.networking.connection_manager import ConnectionManager
from app.core.networking.message_bus import MessageBus
from app.core.networking.network_router import NetworkRouter
from app.core.networking.network_policy import NetworkPolicyManager


class NetworkingCoordinator:
    def __init__(self):
        self.connection_manager = ConnectionManager()
        self.message_bus = MessageBus()
        self.network_router = NetworkRouter()
        self.network_policy = NetworkPolicyManager()

    def add_connection(self, node_id, metadata):
        self.connection_manager.add_connection(
            node_id,
            metadata
        )

    def get_connection(self, node_id):
        return self.connection_manager.get_connection(
            node_id
        )

    def publish_message(self, channel, message):
        self.message_bus.publish(
            channel,
            message
        )

    def consume_message(self, channel):
        return self.message_bus.consume(
            channel
        )

    def add_route(self, destination, route):
        self.network_router.add_route(
            destination,
            route
        )

    def get_route(self, destination):
        return self.network_router.get_route(
            destination
        )

    def set_policy(self, name, value):
        self.network_policy.set_policy(
            name,
            value
        )

    def get_policy(self, name):
        return self.network_policy.get_policy(
            name
        )

    def status(self):
        return {
            "connections": self.connection_manager.status(),
            "message_bus": self.message_bus.status(),
            "routes": self.network_router.status(),
            "policies": self.network_policy.status(),
        }
