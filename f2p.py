import requests
import pandas as pd
from bs4 import BeautifulSoup
import matplotlib.pyplot as plt
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
import os
import matplotlib.patheffects as path_effects
import time
import cairosvg

playerlist = [
    "MakingTiaras",
    "Powzor",
    "Key Basher",
    "Sexychocolat",
    "teddyfeaces",
    "Vaivada",
    "SQWEEZY",
    "Bald Unne",
    "uim chummy",
    "Teace",
    "Lisciafael",
    "Ugly 0gres",
    "Fanfare 2",
    "4ever 10hp",
    "3 2 1",
    "ActualHorn",
    "Freckled Dad",
    "Janne Ahonen",
    "F2PKnoedaway",
    "F2P Agil",
    "400 Jay",
    "Romans ch 12",
    "Danspotatoe",
    "Coldfingers3",
    "Eirerie",
    "Frogmask",
    "Nicewario",
    "Helplessbob",
    "Ironagnusdei",
    "Bonecreep",
    "I have boob",
    "Few Word",
    "Ui Bino",
    "F2p1skillaat",
    "osaatfree",
    "Minlvlskilla",
    "Quthalos",
    "Suckonthis4",
    "DJ9",
    "H0LEY SHEET"
]

for x in playerlist:
    name = x.replace(' ', '_')


    url = "https://templeosrs.com/api/player_stats.php?player=" + name + "&Primary_ehp=f2pim"

    response = requests.get(url)
    print(response.status_code)   # HTTP status code (200 = OK)
    print(response.json())        # Parse JSON response

    info = response.json()['data']['info']
    stats = response.json()['data']

    rankurl = "https://templeosrs.com/player/stats.php?player=" + name

    rankresponse = requests.get(rankurl)
    soup = BeautifulSoup(rankresponse.text, "html.parser")

    titles = soup.find_all("a", class_="skill-link")
    rank = titles[0].text
    iconcontainer = soup.find("div", class_="temple-comp-icon-container")
    titles = [img.get("title") for img in iconcontainer.find_all("img")]
    statdisplay = soup.find("div", class_="stat-display")
    ehptype = statdisplay.get_text(separator="\n", strip=True).splitlines()[0].replace("EHP-", "")

    if "justify" in titles:
        print("found!!!!!!!!!")
    
    print(titles)

    acctypelist = {
        'Iron Man': 'Ironman',
        'Hardcore Iron Man': 'Hardcore Ironman',
        'Ultimate Iron Man': 'Ultimate Ironman',
        'Group Iron Man': 'Group Ironman'
    }

    acctype = ''

    for key in acctypelist:
        print(key)
        if key in titles:
            acctype = acctypelist[key]

    if acctype == '':
        acctype = 'Reg'
    
    if 'Level-3' in titles:
        finalacctype = 'Level 3 ' + acctype
    else:
        finalacctype = acctype


    print(ehptype)
    print(finalacctype)
    print(rank)

    header_info = {
        "Username": info.get("player_name_with_capitalization"),
        "F2P Rank": rank.replace("\n", ""),
        "Country": info.get("Country"),
        "Clan Preference": info.get("Clan preference")
        }

    filtered = {
    "Overall": {"Experience": format(stats.get("Overall"), ","), "Level": stats.get("Overall_level")},
    "Attack": {"Experience": format(stats.get("Attack"), ","), "Level": stats.get("Attack_level")},
    "Strength": {"Experience": format(stats.get("Strength"), ","), "Level": stats.get("Strength_level")},
    "Defence": {"Experience": format(stats.get("Defence"), ","), "Level": stats.get("Defence_level")},
    "Hitpoints": {"Experience": format(stats.get("Hitpoints"), ","), "Level": stats.get("Hitpoints_level")},
    "Ranged": {"Experience": format(stats.get("Ranged"), ","), "Level": stats.get("Ranged_level")},
    "Magic": {"Experience": format(stats.get("Magic"), ","), "Level": stats.get("Magic_level")},
    "Prayer": {"Experience": format(stats.get("Prayer"), ","), "Level": stats.get("Prayer_level")},
    "Cooking": {"Experience": format(stats.get("Cooking"), ","), "Level": stats.get("Cooking_level")},
    "Fishing": {"Experience": format(stats.get("Fishing"), ","), "Level": stats.get("Fishing_level")},
    "Woodcutting": {"Experience": format(stats.get("Woodcutting"), ","), "Level": stats.get("Woodcutting_level")},
    "Firemaking": {"Experience": format(stats.get("Firemaking"), ","), "Level": stats.get("Firemaking_level")},
    "Mining": {"Experience": format(stats.get("Mining"), ","), "Level": stats.get("Mining_level")},
    "Smithing": {"Experience": format(stats.get("Smithing"), ","), "Level": stats.get("Smithing_level")},
    "Crafting": {"Experience": format(stats.get("Crafting"), ","), "Level": stats.get("Crafting_level")},
    "Runecraft": {"Experience": format(stats.get("Runecraft"), ","), "Level": stats.get("Runecraft_level")}
}

    # Add empty "Icon" column
    df = pd.DataFrame.from_dict(filtered, orient="index").reset_index()
    df.rename(columns={"index": "Skill"}, inplace=True)

    # --- Plot setup ---
    fig, ax = plt.subplots(figsize=(8, 5))
    fig.patch.set_facecolor("black")
    ax.axis("off")

    # --- Background image ---
    bg_path = "icons/background.png"  # replace with your image file
    if os.path.exists(bg_path):
        bg_img = plt.imread(bg_path)
        ax.imshow(bg_img, extent=[0, 1, 0, 1], transform=ax.transAxes, zorder=0, aspect='auto')

    # --- Build table ---
    table = ax.table(cellText=df.values,
                    colLabels=df.columns,
                    loc="center",
                    cellLoc="center")

    table.auto_set_font_size(False)
    table.set_fontsize(11)
    table.scale(1.2, 1.2)

    # --- Style header row ---
    for (row, col), cell in table.get_celld().items():
        if row == 0:
            cell.set_text_props(weight="bold", color="white")
            cell.set_facecolor("#4C72B0")
        else:
            # Make other cells transparent
            # White text
            cell.set_text_props(color="white", weight="bold" if row == 0 else "normal")
            # Add black outline around text
            txt = cell.get_text()
            txt.set_path_effects([path_effects.Stroke(linewidth=2, foreground="black"),
                                path_effects.Normal()])
            # White borders
            cell.set_edgecolor("gray")
            cell.set_facecolor((1, 1, 1, 0))  # fully transparent

    # --- Add custom header above the table ---
    header_text = (
        f"Username: {header_info['Username']}   "
        f"Country: {header_info['Country']}   "
    )
    fig.suptitle(header_text, fontsize=12, weight="bold", y=0.95, color="white")

    ax.text(0.33, 0.96,
        f"F2P Rank: {header_info['F2P Rank']}\n EHP type: {ehptype}",
        ha="center", va="bottom", fontsize=9, weight="bold", color="white",
        bbox=dict(facecolor="red", alpha=0.6, boxstyle="round,pad=0.3"),
        transform=ax.transAxes)
    
    ax.text(0.67, 0.96,
        f"Account Type:\n {finalacctype}",
        ha="center", va="bottom", fontsize=9, weight="bold", color="white",
        bbox=dict(facecolor="red", alpha=0.6, boxstyle="round,pad=0.3"),
        transform=ax.transAxes)

    starting_y = 0.865
    for key in filtered:
        img_path = "icons/skill_icon_" + key + ".gif"  # replace with your image file
        if os.path.exists(img_path):
            img = plt.imread(img_path)
            imagebox = OffsetImage(img, zoom=0.9)  # zoom controls size

            # (0.5, 0.95) is the position in axes fraction (centered at top)
            ab = AnnotationBbox(imagebox, (0.2, starting_y),
                                xycoords='axes fraction',
                                frameon=False)
            ax.add_artist(ab)
            starting_y = starting_y - 0.0520

    acctypeiconlist = {
        'Ironman': 'Ironman_badge.png',
        'Hardcore Ironman': 'Hardcore_badge.png',
        'Ultimate Ironman': 'Ultimate_badge.png',
        'Group Ironman': 'gim_badge.png'
    }

    for key, value in acctypeiconlist.items():
        print(key)
        if key in finalacctype:
            print(value)
            print('@@@@@@@@@@')
            img_path = "icons/" + value  # replace with your image file
            if os.path.exists(img_path):
                img = plt.imread(img_path)
                imagebox = OffsetImage(img, zoom=1.1)  # zoom controls size

                # (0.5, 0.95) is the position in axes fraction (centered at top)
                ab = AnnotationBbox(imagebox, (0.88, 1.0),
                                    xycoords='axes fraction',
                                    frameon=False)
                ax.add_artist(ab)
        if 'Level 3' in finalacctype:
            img_path = "icons/3_badge.svg" # replace with your image file
            png_path = "icons/3_badge.png"
            cairosvg.svg2png(url=img_path, write_to=png_path)
            if os.path.exists(png_path):
                img = plt.imread(png_path)
                imagebox = OffsetImage(img, zoom=0.03)  # zoom controls size

                # (0.5, 0.95) is the position in axes fraction (centered at top)
                ab = AnnotationBbox(imagebox, (0.94, 0.998),
                                    xycoords='axes fraction',
                                    frameon=False)
                ax.add_artist(ab)


    # --- Save to PNG ---
    plt.savefig(name + "_skills_table.png", dpi=300, bbox_inches="tight")
    plt.show()

    plt.close()  # close the figure when done

    time.sleep(6)


