import datetime
import logging
import os
import pathlib
import sys

from configparser import ConfigParser


class LoggerServices:
    """
    This class contains the various methods needed to log and notify
    messages in a log file for each script run

     Args
        Required: none
        Optional: none

    Alerts: CRITICAL | WARN | ERROR | INFO | DEBUG

    Logging: none

    """

    __author__ = "Barry Onizak"
    __version__ = "20251106.1"


    # # # # # End of header # # # #

    def __init__(self):
        super().__init__()
        if "PyRestic" in str(pathlib.PosixPath(os.path.abspath(__file__)).parent.parent):
            self.ROOT_DIR = pathlib.PosixPath(os.path.abspath(__file__)).parent.parent
        else:
            self.ROOT_DIR = pathlib.PosixPath(os.getenv("HOME"))
        self.resource_path = os.path.join(self.ROOT_DIR, "resources")
        self.log_path = os.path.join(self.ROOT_DIR, 'logs') # default log_path
        self.restic_ini = os.path.join(self.getResourcePath(), 'restic.ini')

        self.logger = None
        self.log_file = None
        self.logLevel = ""

    def getRootDir(self):
        return self.ROOT_DIR

    def getResourcePath(self):
        return self.resource_path

    def setLogPath(self):
        self.log_path = os.path.join(self.ROOT_DIR, 'logs')


    def getLogPath(self):
        return self.log_path

    def getLogger(self, name):
        """
        This method creates and returns an object used to log each script run
        """
        self.setLogLevel()
        self.setLogFile()
        self.logger = logging.getLogger(name)
        logging.basicConfig(filename=self.log_file,
                            level=self.logLevel,
                            format=' %(asctime)s: %(levelname)s: %(message)s',
                            datefmt='%Y/%m/%d %H:%M:%S',
                            force=True)
        return self.logger

    def setLogFile(self):
        """
        This method sets log file name to be written to for each script run
        """
        self.log_file = os.path.join(self.getLogPath(),
                                     f'{str(os.path.basename(sys.argv[0])).replace(".py", "")}.'
                                     f'{self.file_date()}.log')

    def getLogFile(self):
        return self.log_file

    def setLogLevel(self):
        ini_results = self.ini_parser( "logging",)
        self.logLevel = (ini_results["level"])

    def getLogLevel(self):
        return self.logLevel

    """ Opening and Closing the log file """
    def openLogFile(self):
        """
        This method opens the logfile and prepends the starting info
        """
        try:
            if os.path.exists(self.log_file):
                fo = open(self.log_file, 'a', encoding='utf-8')
                print(f'\nUsing logfile {self.log_file}')
            else:
                fo = open(self.log_file, 'w', encoding='utf-8')
                print(f'\nCreated logfile {self.log_file}')

            fo.write("\n\n")
            fo.write(self.startScriptLine())
            fo.write("\n")
            fo.close()
        except IOError as ioe:
            msg = f'Log file {self.log_file} write error. {ioe}.'
            print(f'{self.date()}: {msg}')

    def closeLogFile(self):
        """
        This method appends the closing log info and closes the logfile
        """
        try:
            fo = open(self.log_file, 'a', encoding='utf-8')
            fo.write("\n")
            fo.write(self.endingScriptLine())
            fo.write("\n")
            fo.close()
        except IOError as ioe:
            msg = f'Log file {self.log_file} write error. {ioe}.'
            print(f'{self.date()}: {msg}')

    """ Message Formatting """
    def starting_template(self, parameter_list, args):
        """
        This method takes a list of cmd line args
        passed and displays each running script in a similar view
        """
        self.info(self,f'Starting {self.getScriptName()}')
        self.info(self,f"Extracting input params: {(' '.join(map(str, parameter_list)))}")
        self.info(self,f"Script Version {self.get_script_version(args)}")
        self.info(self,f"Log Level {self.getLogLevel()}")

    @staticmethod
    def getScriptName():
        """
        This method returns the script name
        """
        return str(os.path.basename(sys.argv[0])).split('.')[0]

    @staticmethod
    def separationBar():
        """
        This method returns a 30 char separation bar
        """
        return 80 * f'='

    def startScriptLine(self):
        """
        This method returns the script logfile opening info
        """
        script_path = os.path.normpath(os.path.join(os.popen("pwd").read().strip('\n'), str(sys.argv[0])))
        if not os.path.isfile(script_path):
            print('No such script name in toolkit folder..exiting')
            sys.exit(1)

        script_start = f'{self.separationBar()} \n Starting script {script_path} \n{self.separationBar()}'
        return script_start

    def endingScriptLine(self):
        """
        This method takes a list of cmd line args
        passed and displays each running script in a similar view
        """
        script_path = os.path.normpath(os.path.join(os.popen("pwd").read().strip('\n'), str(sys.argv[0])))
        script_end = f'{self.separationBar()} \n End of script {script_path} \n{self.separationBar()}'
        return script_end

    """ Message Alerts """

    @staticmethod
    def critical(msg):
        """
        This method takes a message and logs it as a
        CRITICAL to the script run log
        """
        logging.critical(msg)
        return None

    @staticmethod
    def error(self, msg):
        """
        This method takes a message and logs it as an
        ERROR  to the script run log
        """
        logging.error(msg)
        return None

    @staticmethod
    def warn(self, msg):
        """
        This method takes a message and logs it as an
        WARNING to the script run log
        """
        logging.warning(msg)
        return None

    @staticmethod
    def info(self, msg):
        """
        This method takes a message and logs it as an
        INFO to the script run log
        """
        logging.info(msg)
        return None

    @staticmethod
    def debug(self, msg):
        """
        This method takes a message and logs it as a
        DEBUG message to the script run log
        """
        logging.debug(msg)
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

    @staticmethod
    def get_script_version(args):
        if hasattr(args, 'version'):
            return args.version
        else:
            return "UNKNOWN"

    def ini_parser(self, section:str):
        ini_results = {}
        # create a parser
        parser = ConfigParser()
        # read config file
        parser.read(self.restic_ini)
        if os.path.exists(self.restic_ini):
            if parser.has_section(section):
                params = parser.items(section)
                for param in params:
                    ini_results[param[0]] = param[1]
                return ini_results
            else:
                logging.critical(f'A Section {section} not found in the {self.restic_ini} file')
                sys.exit(1)
        else:
            logging.critical(f'Database ini file {self.restic_ini} was not found.')
            sys.exit(1)