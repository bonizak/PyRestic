import argparse
import subprocess
import sys

from CommonOs import OsServices as os_services

class PyRestic(os_services):
    """
       This class contains the methods to manage the PyRestic App

       Args
           Required: none
           Optional: none

       Alerts: CRITICAL | WARN | ERROR | INFO | DEBUG

       Logging: As in the common logger 

       """

    __author__ = "Barry Onizak"
    __version__ = "20251106.1"

    def __init__(self, **kwargs):
        super().__init__()
        self.repo = None
        self.args = None

    def parseCommandLine(self):
        """
        This method sets up, parses and returns the command line arguments passed to script, it inherits
        common command line arguments such as notify ops from the CommonArgs.py
         """
        try:
            parser = argparse.ArgumentParser(prog=str(sys.argv[0]),
                                             usage="%(prog)s Back up your file systems.")
            parser.set_defaults(version=self.__version__)
            meGroup = parser.add_mutually_exclusive_group()
            meGroup.add_argument("-repo", required=False,
                                 help=f'Select the 2-part repository name you wish to operate on. ')
            self.args = parser.parse_args()
        except Exception as e:
            print(
                f'An exception occurred which caused the command line argument to not parse, investigate {e}')
        else:
            return self.args
        
    def run_Restic(self):
        self.repo = self.args.repo
        repo_loc = ""
        restic_pwFile = os_services.ini_parser(self, "restic_pwFile")["resticpw"]
        repo_primary, repo_secondary = self.args.repo.split(".")

        repo_contents_dict = os_services.ini_parser(self, "contents")
        repo_folder_dict = os_services.ini_parser(self, "repos")

        for key, value in repo_folder_dict.items():
            if key == self.repo.lower():
                repo_loc = value

        for key, value in repo_contents_dict.items():
            if key == self.repo.lower():
                backup_locs = value.split(",")
                for backup_loc in backup_locs:
                    backup_loc = backup_loc.strip("\"")
                    restic_cmd = f"-r {repo_loc} --password-file {restic_pwFile} backup {backup_loc}"
                    backup_rc = subprocess.run(["restic", restic_cmd ], check=True, shell=True, capture_output=True )
                    print(backup_rc)


# =================================
if __name__ == '__main__':
    obj = PyRestic()
    obj.getLogger(__name__)
    args = obj.parseCommandLine()
    obj.openLogFile()
    obj.starting_template(sys.argv[1:], args)
    obj.run_Restic()
    obj.closeLogFile()