# Файл: medicine_group.py
from general import general

class medicine_group(general):
    def __init__(self, code=0, name=''):
        general.__init__(self, code, name)