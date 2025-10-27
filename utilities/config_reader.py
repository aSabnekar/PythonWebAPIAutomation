import configparser
from pathlib import Path

class ConfigReader:
    """INI config reader with default_env support.""" 
    def __init__(self, path='config.ini'):
        self.path = Path(path)
        self.config = configparser.ConfigParser()
        if self.path.exists():
            self.config.read(self.path)
        else:
            self._create_sample()

    def _create_sample(self):
        self.config['settings'] = {'default_env': 'demo'}
        self.config['demo'] = {'base_url': 'https://demo.example.com'}
        self.config['dev'] = {'base_url': 'https://dev.example.com'}
        with open(self.path, 'w') as f:
            self.config.write(f)

    def get(self, section, option, fallback=None):
        return self.config.get(section, option, fallback=fallback)

    def has_option(self, section, option):
        return self.config.has_option(section, option)
