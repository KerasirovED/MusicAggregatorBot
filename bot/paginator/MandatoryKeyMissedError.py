
class MandatoryKeyMissedError(ValueError):
    def __init__(self, missed_key):
        super().__init__(f'Mandatory key "{missed_key}" was not provided!')
