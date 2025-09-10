import numpy
import json
from git import Repo
import getpass



def gitPushTestFile():
    repo = Repo("C:/users/arjenvanhoeve/source/repos/PythonTest")
    origin = repo.remotes.origin

    # Path to file that’s in .gitignore
    file_path = "ignored_file.txt"

    # Stage the file, bypassing .gitignore
    repo.git.add(file_path, force=True)

    # Commit
    repo.index.commit("Force add ignored file")

    # Push
    origin.push()

print('test')

print(getpass.getuser())
gitPushTestFile()