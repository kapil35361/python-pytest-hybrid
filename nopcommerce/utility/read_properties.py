import configparser

config = configparser.RawConfigParser()
config.read(".\\configuration\\config.ini")

class Read_config:

    @staticmethod
    def read_url():
        url=config.get('admin login info','admin_page_url')
        return url

    @staticmethod
    def read_username():
        username=config.get('admin login info','username')
        return username

    @staticmethod
    def read_password():
        password = config.get('admin login info','password')
        return password

    @staticmethod
    def read_invalid_username():
        invalid_username=config.get('admin login info','invalid_username')
        return invalid_username

    @staticmethod
    def read_invalid_password():
        invalid_password=config.get('admin login info','invalid_password')
        return invalid_password
