# Install Breeze Studio

Studio is a PC window for managing and making cheats. You do not need it just to use them.

## Install

1. Install **Python 3** from [python.org](https://www.python.org/downloads/). On Windows, keep "py launcher" ticked. On Linux, also install `python3-tk`.
2. Download `pc_app.zip` from the [latest Breeze Studio release](https://github.com/tomvita/Breeze-Studio/releases/latest).
3. Unzip it into a folder of its own. Keep the `studio` folder beside `breeze_studio.py`.
4. Double-click `breeze_studio.bat`. Outside Windows, run `python3 breeze_studio.py` in that folder.
5. The first time, Studio lists the Python packages it needs and offers to install them. Choose **Yes**.

To write ASM cheats in Studio, also install Keystone:

```powershell
py -m pip install keystone-engine
```

## Connect it

Start what Studio talks to first. Then type the address and code at the top and press **Connect**.

=== "Switch"

    1. Put the Switch and the PC on the same network.
    2. On the Switch, start the game, then Breeze.
    3. Turn on **Settings > PC connect**. Its label shows an address and a code.
    4. Type both into Studio.

    ![PC connect in Breeze's settings](../images/pcapp_01_settings_pc_connect.jpg)

=== "Emulator"

    1. Start the game, then [emuhost](emuhost.md).
    2. Address `127.0.0.1`, code `1234`.

    The Lichii fork from tomvita needs no emuhost: turn on **Configure > Debug > Enable PC connect** and use the code shown there.

=== "PC game"

    1. Start the game, then [pchost](pchost.md).
    2. Address `127.0.0.1`, code `1234`.

**You should now see** the game's name, Title ID and Build ID at the top of the window.

![Breeze Studio connected to a Switch](../images/studio_03_cheats.jpg)

## The tabs you will use first

| Tab | For |
|---|---|
| **Cheats** | Switch, edit, import and save cheats |
| **Search** | Find a value in memory |
| **Memory** | Look at the memory around an address |
| **Objects** | Find values by name in Unity, Unreal and GameMaker games |
| **Watch** | See which code touches a value |
| **Code** | Read and change the game's code |

!!! warning "On a Switch, the game stops while Breeze is shown"
    Nothing changes in a stopped game, so searches and watches find nothing new. Use the button at the top of Studio to hide Breeze, play, then come back.

## If it does not connect

| Studio says | Do this |
|---|---|
| nothing answers | Start Breeze's PC connect, emuhost or pchost first |
| no answer | Check the address, that the Switch is awake with Breeze open, and that both are on the same network, not a guest network or VPN |
| wrong code | Type the code the Switch or emulator shows |

<p class="checked">Checked against the documentation of Breeze Studio 0.28. Some pictures show an older version.</p>
