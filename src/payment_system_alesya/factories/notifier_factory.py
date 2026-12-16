from payment_system_alesya.config import Config
from payment_system_alesya.notifier import EmailAlertsListener, LoggingListener, Notifier


def create_notifier(config: Config) -> Notifier:
    notifier = Notifier(listeners=[])

    if config.notification_email:
        notifier.subscribe(
            EmailAlertsListener(
                email=config.notification_email, message=config.notification_message
            )
        )

    if config.log_file:
        notifier.subscribe(
            LoggingListener(filename=config.log_file, message=config.notification_message)
        )

    return notifier
