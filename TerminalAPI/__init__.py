import tkinter
import TerminalAPI.libs.github_content_downloader as downloader
from datetime import datetime as date
import os

import frontend.Menu.root
from TerminalAPI.libs.generate_play_space import Level, Generate
from TerminalAPI.libs.Logger import Logger
from TerminalAPI.libs.access import TerminalAPI
from TerminalAPI.libs.generate_play_space import _based


class paths:
    """
    This class use for get path of some application directory.
    This may be used for create custom file needs your dependency for work.
    """

    def __check(self):
        lst = [self.get_comp_dir(), self.get_app_dir(), self.get_res_dir(), self.get_logs_dir(), self.get_levels_dir()]
        for directory in lst:
            if not os.path.exists(directory):
                os.mkdir(directory)

    def __init__(self):
        self.__check()

    def get_comp_dir(self) -> str:
        """
        THis function needs to get HCC directory.
        :return: HCC directory
        """
        return f"{os.environ['SYSTEMDRIVE']}/Users/{os.path.abspath(inspect.getsourcefile(lambda: 0)).split("\\")[2]}/AppData/Roaming/HCC"

    def get_app_dir(self) -> str:
        """
        This function needs to get base application directory for some reason.
        If you want to get resources or levels directory see others funcs.

        :return: String with base application directory
        """
        return f"{self.get_comp_dir()}/Terminal"

    def get_res_dir(self) -> str:
        """
        This function needs to get resource application directory.
        In resource directory are situated langs, dependencies and other.

        :return: String with base application resource directory.
        """
        return f"{self.get_app_dir()}/Resources"

    def get_logs_dir(self) -> str:
        """
        This function needs to get directory with all application logs.
        You can do custom message in log file, for this see API().log()

        This function isn't often use, but you can use it.

        :return: String with base application logs directory.
        """
        return f"{self.get_app_dir()}/logs"

    def get_levels_dir(self) -> str:
        """
        This function needs to get directory with all game levels.

        You must think that you can open level file, but if you do this not correct file may be damaged.
        Please, if you can not open the file not open it.

        This function isn't often use, but you can use it.

        :return: String with base application logs directory.
        """
        return f"{self.get_app_dir()}/Levels"


class github:
    """
    This class use for download some files from Github.
    It may be useful for download dependencies or need files that cannot be downloaded with install.

    This class work on github-content-downloader 0.1.3 library.
    Thank you, soykot2910, for this beautiful library!

    See also: Authors
    """

    def download_content(self, url: str, folder: str = f"{paths().get_res_dir()}/dependencies/{date.now()}") -> str:
        """
        This function needs to download files from Github.
        In :arg url: you must give actual url to repository that you want to download.
        Common all files download to base resources directory.
        See also: API.paths().get_res_dir()

        If you want to download single file, give: https://github.com/{Github username}/{repository name}/blob/{branch}/{path file in your Github tree}.
        For download full repository give: https://github.com/{Github username}/{repository name}.
        You also can download specific folder, for this give: https://github.com/{Github username}/{repository name}/tree/{branch}/{path file in your Github tree}.

        :param url: url for some Github content
        :param folder: folder where will download this content
        :return: String with folder, where are located downloaded content; and None if library cannot download this content for some reason.
        """
        result = False
        try:
            result = downloader.download_from_github(url=url, dest_folder=folder)
        except ValueError as e:
            Logger().log(f"Error attempt to download file from Github. Error from library: \"{e}\"")
        finally:
            if result:
                return folder
            else:
                return None


def change_terminal_tkinter_window(changed_root: tkinter.Tk):
    """
    This function needs to replace old tkinter window to changed tkinter window.
    Other attempts to change window can bring to exemptions, so please don't replace it by yourself.
    NOTE: all changes will apply only after update window.

    :param changed_root: changed tkinter window.
    :return: None
    """

    frontend.Menu.root.MENUs = changed_root


def get_new_level_name(self) -> str:
    """
    This function needs to get new name for level.
    This name is special and never repeat.

    :return: new level name
    """

    return self.gen_name()


def get_list_items(self) -> list[str]:
    """
    This function needs to get list with all names of items.
    See also: self.get_str_of_item()

    :return: list with all names of items.
    """

    return self.get_list_items()


def get_random_item(self) -> _based:
    """
    This functions needs to get random item of exiting.

    :return: object of some item
    """

    return self.get_random_item()


def get_str_of_item(self, obj: _based) -> str:
    """
    This function needs to get string with name of some item that can be generated in Level.
    This function is exiting because all functions of the Terminal use the specific names of items.
    If you use not these names can be appeared exemptions.

    :param obj: object of some item that can be generated in Level
    :return: the string with name of this item
    """

    return self.str(obj)


def get_lang(self) -> str:
    """
    This function needs to get current the Terminal language.
    Custom languages also work.

    :return: String with current language
    """

    return self.get_lang()


def get_lang_item(self, item: str, args: dict = None) -> list[str]:
    """
    This function needs to use languages.
    This function search need string in difficult languages preset and return it in setting.
    :param item: Search name.
    :param args: Args which can be replaced in original message.
    :return: message which was created for this name.
    """

    return self.__getitem__(item, args)


def set_lang(self, lan: str):
    """
    This function needs to set language to the Terminal and use it.
    You can create custom languages preset. Read about this in documentation.
    :param lan: language name (this name can be changed in getter.json this language)
    :return: None
    """

    self.set_lang(lan)


def log(self, message: str, prefix: str = ""):
    """
    This function needs to write a logs for the Terminal, but you can also use it.
    All logs you can find in '{System Disk}/Users/{System User}/AppData/Roaming/HCC/Terminal/logs' and all logs saving there.

    :param message: message, that you want to write to log file.
    :param prefix: dependency prefix; if you will pass this param, that in file you dependency easier to find.
    :return: None
    """

    self.log(message, prefix)


def clear_stack(self, password) -> bool:
    """
    This function needs to clear stack file.
    This function common use when the Terminal stopped or will close.
    :param password: Stack clear password
    :return: True - if clear is successful and False - if clear is unsuccessful
    """

    return self.clear(password)


def get_stack(self) -> dict:
    """
    This function needs to get stack.
    :return: Stack (dict)
    """
    return self.get_stack()


def controller(self, data):
    """
    This function needs to write information in stack.txt file (further stack).
    Stack - file with whole base important information, which need for work the Terminal.
    Stack keeps information only while the Terminal work, after stop stack will be cleared.

    In stack information write on this example: "{Key}{Spliter}{Value}"

    You must pass:
        If data instance of list:
            * List must have only two args and in stack write on: "{list[0]}{Spliter}{list[1]}"
        If data instance of str:
            * NOT WORKING (Coming soon)
        If data instance of dict:
            * This modification work with a big count information.
            * Write in stack on: "{Key}{Spliter}{Value}"

    :param data: what you want to write to stack file.
    :return: None
    """

    self.controller(data)


def get_level() -> Level:
    """
    This function needs to get current level.
    :return: current object of Level.
    """
    return TerminalAPI().get_level()


def save_level():
    """
    This function needs to save current level from file activate.json to level file.
    :return: None
    """

    save_level()


def generate_level() -> Level:
    """
    This function needs to generate new level, save generated level to file and return it.
    Everyone level create with custom random seed and it to prioritize level's difficulty.

    If you want to manage level that you create use self.construct_generate_level()

    :return: new object of Level
    """

    return self.generate()


def construct_generate_level(difficulty: int, name: str) -> Level:
    """
    This function needs to generate new level, save generated level to file and return it.
    Everyone level create with custom random seed and it to prioritize level's difficulty.

    You can set level's difficulty and name there.
    If you are going to keep :arg difficulty: or :arg name: is empty, that better to use self.generate_level().

    :param difficulty: difficulty of creating level
    :param name: name for creating level
    :return: new object of Level with custom params
    """

    return Generate(difficulty, name).generate()