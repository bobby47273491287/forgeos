import sys
sys.path.insert(0,'/usr/share/forgeos')
from PySide6.QtWidgets import QApplication, QDialog, QCheckBox
from PySide6.QtCore import QTimer
from forgeos_hub import HubWindow, STYLESHEET
app=QApplication([]);app.setStyle('Fusion');app.setStyleSheet(STYLESHEET)
w=HubWindow();w.resize(960,1080);w.show()
errors=[];w.show_error=errors.append
# Prove the timeout clears a hanging read-only check and restores Refresh.
w.start_process('status', '/usr/bin/sleep', ['60'])
w.refresh_button.setEnabled(False)
QTimer.singleShot(100, lambda: w.job_timeout('status'))
QTimer.singleShot(300, app.quit);app.exec()
assert 'status' not in w.jobs and w.refresh_button.isEnabled() and errors
# Open the real setup dialog and check the saved choices are restored.
def check_dialog():
    d=app.activeModalWidget(); assert isinstance(d,QDialog)
    boxes=d.findChildren(QCheckBox); assert len(boxes)==5
    boxes[0].setChecked(True);d.accept()
QTimer.singleShot(50,check_dialog);w.show_first_steps()
def recheck():
    d=app.activeModalWidget();assert d.findChildren(QCheckBox)[0].isChecked();d.accept()
QTimer.singleShot(50,recheck);w.show_first_steps()
w.output.setPlainText('Local support report');w.copy_report()
assert app.clipboard().text()=='Local support report'
app.processEvents();assert w.grab().save('/render/hub041.png')
w.close();print('Qt checks passed: timeout recovery, saved setup choices, report copying and rendering')
