from PyQt5.QtWidgets import QTableWidgetItem
from dbtablewidget import dbTableWidget

class GroupsTable(dbTableWidget):
    def __init__(self, library, parent=None):
        dbTableWidget.__init__(self, library=library, parent=parent,
                               header=['Название'])

    def setData(self):
        self.setRowCount(len(self.getLibrary().getGroupCodes()))
        r = 0
        for g in self.getLibrary().getGroupList():
            self.setItem(r, 0, QTableWidgetItem(g.getName()))
            self.appendRowCode(r, g.getCode())
            r += 1