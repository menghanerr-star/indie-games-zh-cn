"""Armoured Commander II 3.0.2 简中补丁构建器。GPL-3.0-or-later。"""
import sys, shutil, hashlib, io, tempfile, zipfile
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
REV = '9d719b69f07ead5c11e690b651cc2efef77072ca'
URL = 'https://codeload.github.com/sudasana/armcom2/zip/' + REV

def rewrite(text, before, after, count=1):
    if text.count(before) != count:
        raise ValueError('原版显示代码与预期不符：' + before)
    return text.replace(before, after)

def report_patch(source):
    # Localize exported fields individually. Player names and tank designations stay intact.
    a = source.index('def ExportLog():')
    b = source.index('\ndef ', a + 1)
    log = source[a:b]
    log = rewrite(log, "open(filename, 'w')", "open(filename, 'w', encoding='utf-8-sig')")
    for label, count in (("campaign.stats['name']", 1), ("GetDateText(campaign.stats['start_date'])", 1),
                         ("GetDateText(campaign.today)", 1), ('GetDateText(day)', 2),
                         ('position.name', 1), ('record', 1), ('text', 1)):
        log = rewrite(log, label + ' + ', 'translate(' + label + ') + ', count)
    for old, new in ((r"'  [Empty]\n\n'", r"'  [' + translate('Empty') + ']\n\n'"),
                     (r"'  KIA\n'", r"'  ' + translate('KIA') + '\n'"),
                     (r"'  Injuries:\n'", r"'  ' + translate('Injuries') + '：\n'"),
                     (r"'  None\n'", r"'  ' + translate('None') + '\n'"),
                     ("k + ': ' + v", "translate(k) + '：' + injury_label(v)")):
        log = rewrite(log, old, new)
    log = log.replace(" + ': ", " + '：").replace(r" + ':\n'", r" + '：\n'")
    return source[:a] + log + source[b:]

def personnel_patch(source):
    # Translate the four rank readouts at display time, never the data tables.
    for person, count in (('c', 1), ('crewman', 1), ('self', 2)):
        field = f"session.nations[{person}.nation]['rank_names'][str({person}.rank)]"
        source = rewrite(source, field, f"rank_label({person}.nation, {field})", count)
    source = rewrite(source, 'self.decoration)', "translate('Decoration: ' + self.decoration))")
    # The original breaks both labels over two rows. Keep the Chinese labels together.
    source = rewrite(source, "display.print(con, 65, 17, 'No Crewman')",
                     "display.print(con, 65, 17, 'Vacant position')")
    source = rewrite(source, "display.print(con, 65, 18, 'Currently in Position')", '')
    source = rewrite(source, "display.print(con, x, 21, 'Normal')",
                     "display.print(con, x, 21, 'Normal Position')")
    source = rewrite(source, "display.print(con, x, 22, 'Position')", '')
    source = rewrite(source, "display.print(crewman_menu_con, 30, 13, 'Current')",
                     "display.print(crewman_menu_con, 30, 13, 'Assigned to')")
    source = rewrite(source, "'(' + self.birthday + ')'", 'birthday_label(self.birthday)')
    source = rewrite(source, "display.print(crewman_menu_con, 38, 4, 'Crewman Report')",
                     "display.print_ex(crewman_menu_con, 45, 4, libtcod.BKGND_NONE, libtcod.CENTER, 'Crewman Report')")
    source = rewrite(source, "display.print(skill_menu_con, 17, 1, 'Add Skill')",
                     "display.print_ex(skill_menu_con, 21, 1, libtcod.BKGND_NONE, libtcod.CENTER, 'Add Skill')")
    # Give Chinese lines room to breathe where the original window has spare rows.
    source = rewrite(source, 'display.print(crewman_menu_con, 62, y, line)\n\t\t\t\ty+=1',
                     'display.print(crewman_menu_con, 62, y, line)\n\t\t\t\ty += 2')
    source = rewrite(source, 'display.print(skill_menu_con, 23, y1, line)\n\t\t\t\t\ty1 += 1',
                     'display.print(skill_menu_con, 23, y1, line)\n\t\t\t\t\ty1 += 2')
    source = rewrite(source, 'display.print(day_outline, 1, y, line)\n\t\t\t\ty += 1',
                     'display.print(day_outline, 1, y, line)\n\t\t\t\ty += 2 if len(lines) <= 8 else 1')
    source = rewrite(source, 'display.print(day_outline, 1, 32,', 'display.print(day_outline, 2, 31,')
    source = rewrite(source, 'display.print_ex(day_outline, 19, 32,', 'display.print_ex(day_outline, 19, 31,')
    source = rewrite(source, 'display.print(day_outline, 3, 33,', 'display.print(day_outline, 2, 33,')
    source = rewrite(source, 'display.print(calendar_main_panel, x, y1, line)\n\t\t\t\ty1+=1\n\t\t\t\tif y1 == y+15:',
                     'display.print(calendar_main_panel, x, y1, line)\n\t\t\t\ty1 += 2 if len(lines) <= 5 else 1\n\t\t\t\tif y1 >= y+15:')
    source = rewrite(source, 'display.print(calendar_main_panel, x, y+19,', 'display.print(calendar_main_panel, x, y+20,')
    source = rewrite(source, 'display.print(calendar_main_panel, x+23, y+19,', 'display.print(calendar_main_panel, x+23, y+20,')
    source = rewrite(source, 'display.print(calendar_cmd_con, 6, 0,', 'display.print(calendar_cmd_con, 10, 0,')
    command_help = 'for line in lines:\n\t\t\t\tdisplay.print(context_con, 0, y, line)\n\t\t\t\ty += '
    source = rewrite(source, command_help + '1', command_help + '2 if len(lines) <= 5 else 1')
    # Four lines of verse and the poet's name in the pause menu.
    for old_y,new_y in ((44,41),(45,43),(46,45),(47,47),(49,50)):
        source = rewrite(source, f'display.print(game_menu_con, 25, {old_y}, ',
                         f'display.print_ex(game_menu_con, 42, {new_y}, libtcod.BKGND_NONE, libtcod.CENTER, ')
    # A returned crewmember may retain the old hospital timer until day end.
    # Show the assigned post and explain the temporary restriction. Keep the rules intact.
    source = rewrite(source, 'if self.field_hospital is not None:\n\t\t\t\tdisplay.print(crewman_menu_con, 39, 13,',
                     'if self.field_hospital is not None and self.current_position is None:\n\t\t\t\tdisplay.print(crewman_menu_con, 39, 13,')
    source = rewrite(source, "if not self.alive or self.field_hospital is not None:\n\t\t\t\ttext = ''",
                     "if not self.alive or self.field_hospital is not None:\n\t\t\t\ttext = 'Returned to duty; advances unavailable' if self.alive and self.current_position is not None else ''")
    # Render the duration together, including the unit, right-aligned under its heading.
    source = rewrite(source, "text = str(days_min) + '-' + str(days_max) + ' days'",
                     'text = recovery_time(days_min, days_max)')
    source = rewrite(source, "if days_min == 0:\n\t\t\t\t\ttext = 'Maximum '\n\t\t\t\telse:\n\t\t\t\t\ttext = str(days_min) + '-'\n\t\t\t\ttext += str(days_max)",
                     'text = recovery_time(days_min, days_max)')
    source = rewrite(source, 'display.print_ex(calendar_main_panel, 50, y,', 'display.print_ex(calendar_main_panel, 58, y,')
    # With nobody in hospital the original shortcuts could select a nonexistent report.
    source = rewrite(source, "elif self.active_calendar_menu == 4:\n\t\t\t\n\t\t\tlibtcod.console_set_default_foreground(calendar_cmd_con, ACTION_KEY_COL)",
                     "elif self.active_calendar_menu == 4 and self.hospital:\n\t\t\tlibtcod.console_set_default_foreground(calendar_cmd_con, ACTION_KEY_COL)")
    source = rewrite(source, "elif self.active_calendar_menu == 4:\n\t\t\t\t\n\t\t\t\t# select different crewman",
                     "elif self.active_calendar_menu == 4 and self.hospital:\n\t\t\t\tselected_hospital_crewman %= len(self.hospital)")
    # The original reads this flag even when the player commander option is off.
    source = rewrite(source, "if self.options['permadeath'] == True:\n\t\t\t\t\t\t\tcommander_in_a_coma = False",
                     "commander_in_a_coma = False\n\t\t\t\t\t\tif self.options['permadeath'] == True:")
    return source

def menu_patch(source):
    # Settings are shared between the title screen and the in-game pause menu.
    # The small sheet is expanded to 14x14 in Display.load.
    a = source.index('def DisplayGameOptions(')
    b = source.index('\ndef ', a + 1)
    settings = source[a:b]
    settings = rewrite(settings, "text = '8x8'", "text = '14x14'")
    settings = rewrite(settings, "['Short', 'Normal', 'Long']", "['Short', 'Standard pause', 'Long']")
    settings = rewrite(settings, "libtcod.light_blue)", "libtcod.Color(125, 193, 255))")
    settings = rewrite(settings, '\n\t\ty += 1', '\n\t\ty += 2')
    source = source[:a] + settings + source[b:]
    source = rewrite(source, "display.print(game_menu_con, 30, 15, 'Q')",
                     "display.print(game_menu_con, 30, 16, 'Q')")
    source = rewrite(source, "display.print(game_menu_con, 35, 15, 'Save and Quit')",
                     "display.print(game_menu_con, 35, 16, 'Save and Quit')")
    source = rewrite(source, 'DisplayGameOptions(con, WINDOW_XM-10, 38)',
                     'DisplayGameOptions(con, WINDOW_XM-12, 38)')
    a = source.index('def UpdateMainTitleCon(')
    b = source.index('# Main Menu loop', a)
    source = source[:a] + rewrite(source[a:b], '\n\t\t\ty += 1', '\n\t\t\ty += 2') + source[b:]
    # Name each attribute beside the corresponding key, without remapping controls.
    for i in range(4):
        source = rewrite(source, f"display.print(crewman_menu_con, 14, {22+i}, 'Increase')",
                         f"display.print(crewman_menu_con, 14, {22+i}, translate('Increase') + translate(CREW_STATS[{i}]))")
    return source

def field_ui_patch(source):
    # Show all four tab names, even when the tab is not selected.
    for title, panel, menu, selected, end_marker in (
            ('UpdateCalendarCmdCon', 'calendar_cmd_con', 'CC_MENU_LIST', 'active_calendar_menu', '# proceed - start day'),
            ('UpdateCDCommandCon', 'cd_command_con', 'CD_MENU_LIST', 'active_menu', '# supply')):
        start = source.index('def ' + title + '(self):')
        a = source.index('\t\tx = 0\n\t\tfor (text, num, col) in ' + menu, start)
        b = source.index('\t\t' + end_marker, a)
        source = source[:a] + f'\t\tdisplay.command_tabs({panel}, {menu}, self.{selected})\n\n' + source[b:]
    source = rewrite(source, "display.print(cd_command_con, 6, 0, 'Command Menu')",
                     "display.print(cd_command_con, 10, 0, 'Command Menu')")
    source = rewrite(source, "display.print(calendar_cmd_con, 0, 19, 'Use highlighted keys')",
                     "display.print(calendar_cmd_con, 2, 17, 'Switch tabs with 1-4')")
    source = rewrite(source, "display.print(calendar_cmd_con, 0, 20, 'to navigate interface')",
                     "display.print(calendar_cmd_con, 2, 19, 'Press Esc for game menu')")
    # The calendar help panel has spare space for a blank row between commands.
    a = source.index('def UpdateCalendarCmdCon(self):')
    b = source.index('def UpdateCCMainPanel(', a)
    menu = source[a:b]
    for old, new in ((7, 5), (8, 7), (11, 13), (10, 11)):
        for x in (2, 6, 7, 9):
            menu = menu.replace(f'calendar_cmd_con, {x}, {old}, ', f'calendar_cmd_con, {x}, {new}, ')
    source = source[:a] + menu + source[b:]

    # Restore an old log position only when the day still exists. Dates and
    # entries in the original save are left unmodified.
    a = source.index('\t\t\t# if no day selected yet')
    b = source.index('\t\t\tlibtcod.console_set_default_background(calendar_main_panel', a)
    source = source[:a] + (
        '\t\t\tif self.active_journal_day not in self.journal:\n'
        '\t\t\t\tself.active_journal_day = next(iter(self.journal), None)\n'
        '\t\t\t\tself.journal_scroll_line = 0\n'
    ) + source[b:]
    source = rewrite(source, 'GetDateText(self.active_journal_day)', 'GetDateText(self.active_journal_day or self.today)')
    a = source.index('\t\t\t# display journal entries from current scroll position')
    b = source.index('\t\t# field hospital menu', a)
    source = source[:a] + (
        '\t\t\tentries = self.journal.get(self.active_journal_day, [])\n'
        '\t\t\tself.journal_scroll_line = display.journal(calendar_main_panel, entries, self.journal_scroll_line)\n\n'
    ) + source[b:]
    source = rewrite(source, 'keys_list = list(self.journal.keys())',
                     'keys_list = list(self.journal.keys())\n\t\t\t\t\tif not keys_list: continue')
    for value, depth in (('self.today', 7), ('keys_list[i]', 5)):
        line = 'self.active_journal_day = ' + value
        source = rewrite(source, line, line + '\n' + '\t' * depth + 'self.journal_scroll_line = 0')
    a = source.index('\t\t\t\t\tif self.journal_scroll_line < 0:')
    b = source.index('\t\t\t\t\tself.UpdateCCMainPanel(', a)
    source = source[:a] + source[b:]

    # The travel panel used colour alone to convey three different states.
    a = source.index('\t\t\t\tif self.advancing_fire:', source.index('def UpdateCDCommandCon('))
    b = source.index('\t\t# group', a)
    source = source[:a] + (
        "\t\t\t\tdisplay.travel_option(cd_command_con, 30, 'Advancing Fire', self.advancing_fire)\n"
        "\t\t\t\tdisplay.travel_option(cd_command_con, 31, 'Request Air Support', self.air_support_request,\n"
        "\t\t\t\t\t'air_support_level' in campaign.current_week and self.weather['Cloud Cover'] != 'Overcast')\n"
        "\t\t\t\tdisplay.travel_option(cd_command_con, 32, 'Request Arty Support', self.arty_support_request,\n"
        "\t\t\t\t\t'arty_support_level' in campaign.current_week)\n\n"
    ) + source[b:]
    source = rewrite(source, "display.print(cd_command_con, 3, 15, 'Destination is')",
                     "display.print(cd_command_con, 0, 15, 'Enemy holds destination')")
    source = rewrite(source, "display.print(cd_command_con, 3, 16, 'Enemy Controlled')", '')
    source = rewrite(source, "display.print(cd_command_con, 3, 15, 'Strength: '",
                     "display.print(cd_command_con, 0, 16, 'Strength: '")
    source = rewrite(source, "display.print(cd_command_con, 10, 39, 'Proceed')",
                     "display.print(cd_command_con, 10, 39, 'Move to destination')")
    source = rewrite(source, "display.print(cd_command_con, 0, 19, 'Travel Time:')",
                     "display.print(cd_command_con, 0, 20, 'Travel Time:')")
    source = rewrite(source, 'display.print(cd_command_con, 0, 20, text)',
                     'display.print(cd_command_con, 7, 20, text)')
    # Resupply after a casualty used to call two combat-only methods on the
    # day map, crashing before the notification and autosave.
    a = source.index('# check for dead crewman removal')
    b = source.index('# check for player squad replenishment', a)
    supply = rewrite(source[a:b], "self.UpdateCrewInfoCon()", "self.UpdateCDCommandCon()")
    source = source[:a] + rewrite(supply, "self.UpdateScenarioDisplay()", "self.UpdateCDDisplay()") + source[b:]

    # Keep ammunition codes in the original controls and combat calculations.
    for con, x, indent in (('con', 'x+2', '\t\t\t'), ('console', 'x', '\t\t')):
        call = f'display.print({con}, {x}, y, ammo_type)'
        source = rewrite(source, call, f"display.print({con}, {x}, y, 'Ammo: ' + ammo_type)")
        rr, main = ('x+13', 'x+10') if con == 'con' else ('x+11', 'x+8')
        call = f'display.print_ex({con}, {rr}, y, libtcod.BKGND_NONE,\n{indent}\tlibtcod.RIGHT, \'RR\')'
        source = rewrite(source, call, call + '\n' + indent +
                         f"display.print({con}, {x}, y, 'Shell type')\n{indent}" +
                         f"display.print_ex({con}, {main}, y, libtcod.BKGND_NONE, libtcod.RIGHT, 'Main stores')")
    a = source.index('# if weapon is a gun, display ammo info here')
    b = source.index('if weapon.fired:', a)
    marker = 'weapon.DisplayAmmo(context_con, 0, 1)'
    source = source[:a] + rewrite(source[a:b], marker, marker +
                     '\n\t\t\t\tlibtcod.console_set_default_foreground(context_con, libtcod.lighter_grey)\n'
                     '\t\t\t\tdisplay.print_ex(context_con, 17, 8, libtcod.BKGND_NONE, libtcod.RIGHT, loading_label(weapon))') + source[b:]
    # A routed unit's condition used to disappear behind the mouse help text.
    source = rewrite(source, "display.print(unit_info_con, 0, 4, 'Routed')",
                     "display.print(unit_info_con, 20, 3, 'Routed')")
    source = rewrite(source, "session.nations[unit.nation]['adjective'])",
                     "'Nation: ' + session.nations[unit.nation]['adjective'])")
    source = rewrite(source, "libtcod.console_put_char_ex(unit_info_con, 23, 2, 'H',\n"
                     "\t\t\t\t\tlibtcod.light_grey, libtcod.darkest_grey)",
                     "display.print(unit_info_con, 22, 2, 'Hull')")
    source = rewrite(source, "display.print(console, x+8, ys-1, 'HD')",
                     "display.print(console, x+10, y+ys-1, 'Hull Down')")
    source = rewrite(source, 'console, x+10, ys-1, char,', 'console, x+14, y+ys-1, char,')
    source = rewrite(source, "display.print(console, x, ys-1, 'Reduced')",
                     "display.print(console, x+10, y+ys-1, 'Reduced')")
    return ammo_panel(field_spacing(source))

def ammo_panel(source):
    # The red line is the permitted extra load, not the number loaded.
    a = source.index('def AmmoReloadMenu(')
    b = source.index('def CalculateAmmoLoads():', a)
    area = source[a:b]
    area = rewrite(area, "display.print(con, x+2, y+1, 'Extra')",
                   "display.print(con, x+2, y+1, 'Extra capacity')")
    area = rewrite(area, 'libtcod.light_blue)', 'libtcod.light_azure)')
    area = rewrite(area, "display.print(con, x, y+2, 'Used against guns,')",
                   "display.print(con, x, y+2, 'HE targets')")
    area = rewrite(area, "display.print(con, x, y+2, 'Used against armoured')",
                   "display.print(con, x, y+2, 'AP targets')")
    for row, fragment in ((3, 'infantry, and unarmoured'), (4, 'vehicles.'), (3, 'targets.')):
        area = rewrite(area, f"display.print(con, x, y+{row}, '{fragment}')", '')
    # Explain supply and risk with the same ammo count used by the injury roll.
    marker = "display.print(con, x, y, 'Available Ammo Types')"
    area = rewrite(area, marker, marker +
                   "\n\t\t\tdisplay.print(con, x, 46, 'Loading notes')"
                   "\n\t\t\tlibtcod.console_set_default_foreground(con, libtcod.lighter_grey)"
                   "\n\t\t\tdisplay.print(con, x, 48, 'Ready rack benefit')"
                   "\n\t\t\tdisplay.print(con, x, 50, 'Ready rack fallback')"
                   "\n\t\t\textra = sum(weapon.ammo_stores.values()) - weapon.max_ammo"
                   "\n\t\t\tif extra > 0:"
                   "\n\t\t\t\tlibtcod.console_set_default_foreground(con, libtcod.light_orange)"
                   "\n\t\t\t\tdisplay.print(con, x, 52, 'Extra loaded: ' + str(extra))"
                   "\n\t\t\tdisplay.print(con, x, 54, 'Extra load risk')")
    for old in (12, 9, 7, 5, 4, 2, 1):
        new = {12:16, 9:13, 7:11, 5:9, 4:7, 2:4, 1:2}[old]
        a1 = area.index('# command menu')
        b1 = area.index('# list guns in gun list')
        area = area[:a1] + area[a1:b1].replace(f', y+{old}, ', f', y+{new}, ') + area[b1:]
    return source[:a] + area + source[b:]

def field_spacing(source):
    # Move key labels and descriptions together. These changes only affect the
    # three display routines below, never the corresponding input handlers.
    import re
    for menu, start, end, rows in (
            ('cd_command_con', '# supply\n\t\tif self.active_menu == 1:', '# crew\n\t\telif self.active_menu == 2:',
             {3:4, 5:6, 14:15, 15:17, 16:19, 34:32, 35:34}),
            ('cd_command_con', 'elif self.active_menu == 2:', 'elif self.active_menu == 3:', {3:4}),
            ('cd_command_con', 'elif self.active_menu == 3:', 'elif self.active_menu == 4:',
             {3:4, 4:6, 28:24, 30:26, 31:28, 32:30, 36:33, 37:35, 38:37}),
            ('cmd_menu_con', '# Command phase', '# Crew action phase', {2:3, 3:5, 4:7}),
            ('cmd_menu_con', '# Movement phase', '# Shooting phase', {2:3, 3:5, 4:7}),
            ('cmd_menu_con', '# Shooting phase', '# plot the center', {1:0, 2:1, 5:6, 6:7})):
        a = source.index(start, source.index('def UpdateCDCommandCon(' if menu=='cd_command_con' else 'def UpdateCmdCon('))
        b = source.index(end, a+1)
        area = re.sub(r'(' + menu + r', \d+, )(\d+)(?=[,)])',
                      lambda m: m[1] + str(rows.get(int(m[2]), m[2])), source[a:b])
        source = source[:a] + area + source[b:]
    for old, new in ((30,26), (31,28), (32,30)):
        source = rewrite(source, f'display.travel_option(cd_command_con, {old},',
                         f'display.travel_option(cd_command_con, {new},')
    return source

def patch(source):
    source = source.replace('\r\n', '\n')
    # Use the current Python package rather than the old platform-specific DLL bindings.
    start = source.index("if sys.platform == 'darwin':")
    stop = source.index('from configparser import', start)
    source = source[:start] + 'from tcod import libtcodpy as libtcod\nfrom zh_display import display, translate, injury_label, rank_label, recovery_time, birthday_label, loading_label\n' + source[stop:]
    source = source.replace('from textwrap import wrap', 'from zh_display import wrap')
    source = source.replace('libtcod.console_set_custom_font(', 'display.load(')
    source = source.replace('libtcod.console_print_ex(', 'display.print_ex(')
    source = source.replace('libtcod.console_print(', 'display.print(')
    source = source.replace('libtcod.RENDERER_OPENGL2', 'libtcod.RENDERER_SDL2')
    source = field_ui_patch(menu_patch(personnel_patch(source)))
    # Crew nicknames and tank names entered by the player are literal.
    for call in (
        'print(con, 33, 13, player_tank_name)',
        'print(con, x, y, campaign.player_unit.unit_name)',
        'print(console, x, y+2, self.unit_name)',
        'print(con, 33, 11, self.player_unit.unit_name)',
        """print(crew_con, 0, y+1, '"' + position.crewman.nickname + '"')""",
        """print(console, x, y+3, '"' + position.crewman.nickname + '"')""",
        'print_ex(0, 45, 30, libtcod.BKGND_NONE, libtcod.CENTER, text)',
    ):
        source = rewrite(source, 'display.' + call, 'display.' + call[:-1] + ', literal=True)')
    # The AMD 35 entry spells its model nickname differently in the original data.
    source = rewrite(source, "if self.nick_name != '':",
                     "model_name = self.nick_name or self.GetStat('nickname')\n\t\tif model_name:")
    source = rewrite(source, 'libtcod.RIGHT, self.nick_name)', 'libtcod.RIGHT, model_name)')
    # Each weapon has a separate status colour, so advance by its translated width.
    for offset in ('x1', 'x2'):
        source = rewrite(source, offset + ' += len(text)', offset + ' += len(translate(text))')
    # Keep both armour values intact. The source uses T, U and H as local abbreviations.
    start = source.index('def DisplayMyInfo(self, console, x, y, status=True):')
    stop = source.index('\n\tdef ', start + 1)
    card = source[start:stop]
    for old, new in (("y+12, 'Armoured')", "y+12, 'Armour (front/side)')"),
                     ("text = 'T'", "text = translate('Turret')"),
                     ("text = 'U'", "text = translate('Upper Hull')"),
                     ("text = 'H ' + armour", "text = translate('Hull') + ' ' + armour"),
                     ('x+8, y+13,', 'x+10, y+13,')):
        card = rewrite(card, old, new)
    source = source[:start] + card + source[stop:]
    # A clear sky and the Delete key use the same English label.
    a = source.index('def DisplayWeatherInfo(console):')
    b = source.index('\ndef ', a + 1)
    weather = source[a:b]
    for label in ('Cloud Cover', 'Ground'):
        match = "campaign_day.weather[" + repr(label) + "])"
        if weather.count(match) != 1:
            raise ValueError('天气显示函数与预期不一致')
        weather = weather.replace(match, repr(label + ': ') + ' + ' + match)
    source = source[:a] + weather + source[b:]
    # Both the message window and the input prompt pass translated lines to tcod.
    # Keep the separate IBM850 mapping used for European names in DisplayName.
    source = rewrite(source, "line.encode('IBM850')", 'line', 2)
    # The two fatal wound messages in each injury loop need its actual body-part key.
    source = rewrite(source, " + location + ' injury and ", " + k + ' injury and ", 4)
    source = rewrite(source, 'display.print(crewman_menu_con, x, y+1, v)',
                     'display.print(crewman_menu_con, x, y+1, injury_label(v))')
    source = rewrite(source, 'desc[:17]', "translate('Smoke screen' if desc == 'Smoke' else desc)[:17]")
    # Keep the white probability labels legible on the four coloured bands.
    for shade, rgb, count in [('red', '150, 43, 54', 2), ('green', '22, 105, 71', 2),
                              ('darker_green', '17, 68, 53', 1), ('blue', '38, 60, 155', 1)]:
        bg = 'libtcod.console_set_default_background(attack_con, libtcod.'
        source = rewrite(source, bg + shade + ')', bg + 'Color(' + rgb + '))', count)
    a = source.index('def PlayerBailOut(')
    b = source.index('\n\tdef ', a + 1)
    bail = rewrite(source[a:b], "text = 'OK'", "text = 'Unhurt'")
    bail = rewrite(bail, 'wrap(text, 14)', "wrap(injury_label(text or 'Unhurt'), 14)", 2)
    source = report_patch(source[:a] + bail + source[b:])
    return '# Modified for Simplified Chinese and Python tcod 16.2.3 under GPLv3+\n' + source

def build(origin, target):
    import json
    manifest = json.loads((ROOT/'armcom2.sha256.json').read_text('utf8'))
    if target.exists():
        raise FileExistsError('目标目录已存在。请保留原存档并指定一个新的空路径。')
    if origin == '--download':
        print('正在读取作者的公开源码包…')
        with urlopen(URL, timeout=50) as response:
            origin = io.BytesIO(response.read(16_000_000))
    with zipfile.ZipFile(origin) as archive, tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        folder = Path(tmp)/'ArmCom2'
        first = archive.namelist()[0].split('/')[0]
        for name, checksum in manifest.items():
            raw = archive.read(first + '/' + name)
            if not (folder/name).resolve().is_relative_to(folder.resolve()):
                raise ValueError('路径错误')
            if hashlib.sha256(raw).hexdigest() != checksum:
                raise ValueError(f'上游文件版本不匹配：{name}')
            if name == 'armcom2.py':
                raw = patch(raw.decode('utf8')).encode('utf8')
            if name == 'xp_loader.py':
                text = raw.decode('utf8')
                raw = (text[:text.index('from sys import platform')] +
                       'from tcod import libtcodpy as libtcod\n' + text[text.index('import binascii'):]).encode('utf8')
            out = folder/name
            out.parent.mkdir(exist_ok=True, parents=True)
            out.write_bytes(raw)
        (folder/'saved_campaigns').mkdir(exist_ok=True)
        for name in ('zh_display.py', 'armcom2.zh.json', 'IndiePixel16.ttf', 'OFL-Pixel.txt'):
            shutil.copyfile(ROOT/name, folder/name)
        compile((folder/'armcom2.py').read_bytes(), 'armcom2.py','exec')
        folder.rename(target)
    print('构建完成。请切换到目录运行 python armcom2.py：',target)

if __name__ == '__main__':
    if len(sys.argv) not in (2,3):
        sys.exit('用法：python armcom2.py 源码包.zip [新目录名]，或 python armcom2.py --download')
    build(sys.argv[1], Path(sys.argv[2] if len(sys.argv)>2 else 'ArmCom2-zh').resolve())

