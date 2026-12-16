from unittest import IsolatedAsyncioTestCase
from unittest.mock import AsyncMock
from payment_system_alesya.notifier import Notifier


class TestNotifier(IsolatedAsyncioTestCase):

    async def test_notify_subscriber(self):
        listener = AsyncMock()
        notifier = Notifier([])
        notifier.subscribe(listener)

        await notifier.notify_subscribers("paid")

        listener.update.assert_awaited_once_with("paid")