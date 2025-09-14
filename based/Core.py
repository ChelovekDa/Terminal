import inspect
import time
import os
import requests
import json

import frontend.Game.window
import TerminalAPI

class Core:
    """
    This main class for all funcs.
    main.pyw - main class of all APP.

    Subclasses:
    * Cmd - main class for the Terminal console manage.
    """

    def counter(self):
        count = 0
        while True:
            count+=1
            stack().controller({values().get_base_game_time_stack(): count})
            time.sleep(1)

    def get_level(self) -> Level:

        def when_list(obj: list) -> list:
            lst = []
            for i, value in enumerate(obj):
                if isinstance(value, str):
                    lst.append(str(base.get(keyb)))
                elif isinstance(value, list):
                    lst.append(when_list(list(value)))
                elif isinstance(value, bool) or isinstance(value, int):
                    lst.append(value)
                else:
                    Logger().log(
                        f"Cant import unknown data state from activate.json in target of level. Data: <{value}>")
            return lst

        with open("backend/preFiles/app/activate.json", "r") as read_file:
            data = json.load(read_file)
        data = dict(data)
        level = Level([])
        for build_key in data.keys():
            if (build_key == "target"):
                for keya in dict(data.get(build_key)).keys():
                    base = dict(dict(data.get(build_key)).get(keya))
                    command = []
                    for index, keyb in enumerate(base.keys()):
                        if (keyb != "type"):
                            if isinstance(base.get(keyb), str):
                                command.append(f"\"{str(base.get(keyb))}\"")
                            elif isinstance(base.get(keyb), list):
                                command.append(f"[{when_list(list(base.get(keyb)))}]")
                            elif isinstance(base.get(keyb), bool) or isinstance(base.get(keyb), int):
                                command.append(f"{base.get(keyb)}")
                            else:
                                Logger().log(f"Cant import unknown data state from activate.json in target of level. Data: <{base.get(keyb)}>")
                        else:
                            continue
                    class_obj = globals()[keya]
                    FE = "class_obj("
                    for i, val in enumerate(command):
                        FE = FE + val
                        if (len(command) != (i+1)):
                            FE = FE + ", "
                    FE = FE + ")"
                    obj = _based(exec(FE))
                    level.req = obj
            build = dict(data.get(build_key))
            building = Building([])
            for fl_key in build.keys():
                fl = dict(build.get(fl_key))
                floor = Floor([])
                for room in fl.values():
                    floor.append(Room(items=dict(room).get("items"), name=dict(room).get("name"), blocked=dict(room).get("blocked")))
                building.append(floor)
            level.append(building)
        return level

    def save_level(self) -> None:
        name = stack().get_stack().get(values().get_base_level_name_stack_cont())
        path = f"{values().get_base_directory()}/Terminal/Levels/{stack().get_stack().get(values().get_base_level_name_stack_cont())}.json"
        if (name != None and os.path.exists(f"{values().get_base_directory()}/Terminal/Levels/{name}.json")):
            try:
                del name
                open(path, "w+").close()
                with open("backend/preFiles/app/activate.json", "r") as read_file:
                    data = json.load(read_file)
                data = dict(data)
                with open(path, "w") as write_file:
                    json.dump(data, write_file)
                Logger().log(f"Success save active level from activate.json to his file. Save to: <{path}>.")
            except:
                self.Game(self.get_level()).cmd(frontend.Menu.root.MENUs).update_terminal_text(
                    language().__getitem__("save_level_error_message"), username="FATAL ERROR")
                Logger().log(f"In process of save active level was appeared error!")
        else:
            Logger().log(f"Can't save level to <{path}>.")

    def ImageCheck(self) -> bool:
        if (os.path.exists(values().get_base_resources_directory())):
            if (os.path.exists(values().get_base_menu_button_image_directory())):
                return True
            else:
                Logger().log("Attempt to save image..")
                req = None
                for i in range(4):
                    try:
                        req = requests.get(values().get_url_menu_button_image())
                        if (req.status_code == 200):
                            with open(values().get_base_menu_button_image_directory(), 'wb') as f:
                                f.write(req.content)
                            Logger().log("Success attempt save!")
                            del req
                            return True
                    except:
                        Logger().log(f"Lose attempt {i + 1}. Status code: {req.status_code}")
        else:
            os.mkdir(values().get_base_resources_directory())
            Logger().log("Resources directory was been created.")
            Logger().log("Attempt to save image..")
            req = None
            for i in range(4):
                try:
                    req = requests.get(values().get_url_menu_button_image())
                    if (req.status_code == 200):
                        with open(values().get_base_menu_button_image_directory(), 'wb') as f:
                            f.write(req.content)
                        Logger().log("Success attempt save!")
                        del req
                        return True
                except:
                    Logger().log(f"Lose attempt {i+1}. Status code: {req.status_code}")
        return False



