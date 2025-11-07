import datetime
import os
import sys
from pathlib import Path

from CommonLogger import LoggerServices as logger_services


class OsServices(logger_services):
    """This class contains the common OS methods used across all scripts. 
    
    All common OS methods for setting up the various directories, getting OS related env, loading various OS env vars

    Args
        Required: none
        Optional: none

    Alerts: CRITICAL | WARN | ERROR | INFO | DEBUG

    Logging: none
    
    """

    __author__ = "Barry Onizak"
    __version__ = "20240102.1"

    # # # # # End of header # # # #

    def __init__(self):
        """
        This method constructs the CommonOS class object with the basic
        methods needed to set up all script runs
        """
        super().__init__()
        # sets the  path from which all scripts are run
        self.script_path = os.path.join(os.getcwd(), sys.argv[0])
        self.reports_dir = self.setReportDir()  # set the reports dir path
        self.msg = ''

    def setReportDir(self):
        """
        This method sets the report directory
        """
        reports_dir = os.path.join(str(Path.home()), 'reports')

        if not os.path.isdir(reports_dir):
            os.makedirs(reports_dir)

            if not os.path.exists(reports_dir):
                msg = 'Initial setup of reports dir failed, exiting script run!'
                print(f'{self.date()}: {msg}')
                logger_services.error(self, msg)
                sys.exit(1)  # halt the script
        return reports_dir

    def getReportDir(self):
        """
        This method returns the report directory set on the class
        """
        return self.reports_dir

    def haltScript(self):
        """
        This method stop the script  from executing
        """
        msg = 'Halting script!'
        print(f'{self.date()}: {msg}')
        logger_services.error(self, msg)
        return None

    @staticmethod
    def date():
        """
        This method returns a formatted string of the date in YYYY/MM/DD/hh/mm/ss format
        """
        return datetime.datetime.now().strftime('%Y/%m/%d %H:%M:%S')

    @staticmethod
    def file_date():
        """
        This method returns a formatted date string in YYYYMMDD for appending to file names
        """
        return datetime.datetime.now().strftime('%Y%m%d')

    def scriptRunCheck(self):
        """
        This method checks if the script about to be run is
        already running and returns a boolean value
        """
        pass