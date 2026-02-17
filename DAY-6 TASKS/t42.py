class Config:
    def __init__(self, api_key):
        self.__api_key = api_key

    def get_api_key(self):
        return self.__api_key

    def update_api_key(self, new_key):
        if new_key:
            self.__api_key = new_key
