Seasons of Pywel 1.0.18 for Crimson Desert
by Khione

Four seasons that follow the in-game day, changing live while you play.

SEASONS
- The year starts in summer, as the game does: by default each season lasts
  30 in-game days (days 1-30 summer, 31-60 autumn, 61-90 winter, 91-120
  spring, then summer again).
- Spring: fresh green leaves and grass.
- Summer: the game's own look, a few degrees hotter.
- Autumn: golden and orange trees, grass and terrain, near and far.
- Winter: snow on the ground, the trees and objects, dry brown leaves,
  cold that the temperature meter shows, and snowfall.
- No season makes a night colder than -30 degrees where the game's own
  nights are warmer: cold, not deadly. The snow mountains keep the
  game's own cold.
- The desert keeps the game's own temperatures in every season.

WEATHER
- Winter snows often; autumn rains now and then; spring has some rain;
  summer only rarely. Clouds come with the rain and snow.
- In the desert the game's own weather: no season's rain or snow there.
- Deep snow builds up while it snows (the snow depth in the menu) and
  melts after a while without snow, and soon after winter ends.
- The deeper the snow, the colder it gets: up to 6 degrees colder at full
  depth, warming up again as it melts.
- Weather follows the game's clock: sleeping or waiting moves it on too.

CONTROL MENU (F5 - change the key in bin64\Seasons.ini)
- Seasons: By the day (the season follows the calendar) or Fixed (you
  pick the season).
- Length: 3, 7, 14, 30, 45, 60 or 90 days a season.
- Season: in Fixed mode, choose a season and press Enter.
- Deep snow: Default or Off. Off: no deep snow (nor its extra cold); winter
  keeps its snow cover, snowfall and cold.
- The menu also shows the day, the season, the weather and the snow depth.

TESTING MENU (for videos and screenshots)
In bin64\Seasons.ini (DMM: Seasons' config in the ASI tab) set
    [Testing]
    ControlMenu = 1
and restart the game. (Updating from 1.0.1: start the game once with
1.0.2 first - it adds the [Testing] section - or add it yourself.)
The Control Menu then has more rows:
- Weather: Season, Clear, Rain or Snow (with Seasons on Fixed). Forced
  snow builds real snow depth, as snowfall does.
- Top temp.: the day's top temperature everywhere, -40 to +5 degrees.
  Nights are about 16 degrees colder than the top: -25 and colder can
  freeze you and NPCs to death.
- Snow depth: Snowfall (the real one), 0%, 25%, 50%, 75% or 100% - 100%
  shows full deep snow in winter at once.
- Calendar: the first day of a season, to see it change (with Seasons on
  By the day).
Set them back to Season / Snowfall / Game's (and Seasons to By the day)
when done; ControlMenu = 0 hides them again.

INSTALL
With DMM: drop the zip on DMM and turn Seasons on in its ASI tab. DMM puts
Seasons.asi and the Seasons data folder into the game's bin64 (and has its
own ASI loader).

By hand:
1. You need an ASI loader: Ultimate ASI Loader as winmm.dll in bin64.
2. From the zip's Seasons folder, copy Seasons.asi and the Seasons folder
   into your Crimson Desert\bin64 folder, so that you have
   bin64\Seasons.asi and bin64\Seasons\data.
3. Start the game.

The mod changes no game files on disk: the season textures are served from
bin64\Seasons\data while the game runs. Settings are kept in
bin64\Seasons\Seasons.ini, a log in bin64\Seasons\Seasons.log.

UNINSTALL
With DMM: delete Seasons in the ASI tab. By hand: delete bin64\Seasons.asi,
bin64\Seasons.ini and the folder bin64\Seasons.

COMPATIBILITY
- Works with and without ReShade / RenoDX (HDR included).
- The season data is made from one version of the game. A texture the game
  changes in an update keeps the game's own, new picture all year until the
  data is made again; the log names those textures.
- Another mod that replaces one of the same tree, grass or terrain colour
  textures (through DMM) wins: its texture is shown all year, and the log
  names it. Mods that change only a tree's far-away picture, its depth or
  its model may look mixed with the season's colours.
- A mod that replaces the game's climate texture: snow and temperatures are
  still the seasons' own and may not match it.
- Other weather mods may fight with the seasons' weather. Other plugins that
  hook the same game functions are fine: the mod works on top of them.
- A game update may move what the mod uses; it then turns those parts off
  (see the log) until it is updated.
- The "plugin only" download needs the season data of 1.0.5 or later.
