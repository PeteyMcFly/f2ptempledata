import requests
import pandas as pd
from bs4 import BeautifulSoup
import matplotlib.pyplot as plt
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
import os
import matplotlib.patheffects as path_effects
import time

playerlist = [
    # "MakingTiaras",
    # "Powzor",
    # "Key Basher",
    # "Sexychocolat",
    # "iObY L3qNDi",
    # "Vaivada",
    # "SQWEEZY",
    # "Bald Unne",
    # "Euux",
    # "Teace",
    # "ActualHorn",
    # "Uim Iodiin",
    # "Janne Ahonen",
    # "F2PKnoedaway",
    # "F2P Agil",
    # "Frogmask",
    # "Nicewario",
    # "Helplessbob",
    # "Ironagnusdei",
    # "Bonecreep",
    # "Minlvlskilla",
    # "Quthalos",
    # "Suckonthis4",
    # "DJ9",
    # "H0LEY SHEET",
    # "400 Jay",
    # "Romans Ch 12",
    # "Danspotatoe",
    # "Coldfingers3",
    # "Eirerie",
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
        f"Clan: {header_info['Clan Preference']}"
    )
    fig.suptitle(header_text, fontsize=12, weight="bold", y=0.95, color="white")

    ax.text(0.5, 0.98,
        f"F2P Rank: {header_info['F2P Rank']}",
        ha="center", va="bottom", fontsize=14, weight="bold", color="white",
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

    # --- Save to PNG ---
    plt.savefig("skills_table.png", dpi=300, bbox_inches="tight")
    plt.show()

    plt.close()  # close the figure when done

    time.sleep(1)


