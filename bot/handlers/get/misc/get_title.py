
from bot.data_provider.models import Status


def get_title(status: Status, user_name: str) -> str:
    match status:
        case Status.Unlistened:
            return f"{user_name}, тебе осталось послушать:"
        case Status.Listened | Status.FiftyFifty:
            return f"{user_name}, ты послушал:"
