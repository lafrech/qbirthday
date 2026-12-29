"""Status icon"""

from PyQt6 import QtCore, QtGui, QtWidgets

from .aboutdialog import AboutDialog
from .paths import PICS_PATHS
from .preferencesdialog import PreferencesDialog


class StatusIcon(QtWidgets.QSystemTrayIcon):
    """Status icon"""

    def __init__(self, main_window, settings):
        # TODO: enlarge icon to best fit
        super().__init__(QtGui.QIcon(PICS_PATHS["birthday"]), main_window)

        self.main_window = main_window
        self.bday_list = main_window.bday_list
        self.settings = settings

        # TODO: Is there a standard translation in Qt for those menu actions?
        menu = QtWidgets.QMenu()
        menu.addAction(
            QtGui.QIcon.fromTheme("view-refresh"),
            self.tr("Refresh"),
            self.main_window.reload,
        )
        menu.addAction(
            QtGui.QIcon.fromTheme("preferences-other"),
            self.tr("Preferences"),
            lambda: PreferencesDialog(self.settings, self.main_window).exec(),
        )
        menu.addAction(
            QtGui.QIcon.fromTheme("help-about"),
            self.tr("About"),
            lambda: AboutDialog(self.main_window).exec(),
        )
        menu.addAction(
            QtGui.QIcon.fromTheme("application-exit"),
            self.tr("Quit"),
            QtCore.QCoreApplication.instance().quit,
        )

        # Set context menu to open on right click
        self.setContextMenu(menu)

        # Display birthdays on left click
        def tray_icon_activated_cb(reason):
            if (
                reason == QtWidgets.QSystemTrayIcon.ActivationReason.Trigger
                or reason == QtWidgets.QSystemTrayIcon.ActivationReason.DoubleClick
            ):
                # Toggle birthday window visibility
                self.main_window.setVisible(not self.main_window.isVisible())

        self.activated.connect(tray_icon_activated_cb)

        self.show()

    def reload_set_icon(self):
        """Set icon according to birthday status"""
        if self.bday_list.birthdays[0]:
            # Birthday today
            self.setIcon(QtGui.QIcon(PICS_PATHS["birthdayred"]))
        elif self.bday_list.birthdays:
            # Birthday in selected period
            self.setIcon(QtGui.QIcon(PICS_PATHS["birthday"]))
        else:
            self.setIcon(QtGui.QIcon(PICS_PATHS["nobirthday"]))
