{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyMHuoswXk3i3VCvRP5XX+Tp",
      "include_colab_link": true
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "view-in-github",
        "colab_type": "text"
      },
      "source": [
        "<a href=\"https://colab.research.google.com/github/WillisAJones/team-balance/blob/main/good_team.py\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "id": "czUZZBpBbtxX"
      },
      "outputs": [],
      "source": []
    },
    {
      "cell_type": "code",
      "source": [
        "# Another Example\n",
        "\n",
        "%%writefile balance.py\n",
        "\n",
        "def win_pct(wins, losses):\n",
        "    return wins / (wins + losses)\n",
        "\n",
        "def classify(pct):\n",
        "    if pct > 0.7:\n",
        "        return \"strong\"\n",
        "    elif pct > 0.5:\n",
        "        return \"winning\"\n",
        "    else:\n",
        "        return \"losing\"\n",
        "\n",
        "def main():\n",
        "    teams = {\"Texas\": (13, 2), \"Kansas\": (5, 7), \"Duke\": (8, 5), \"SMU\": (12, 1)}\n",
        "    for team, (wins, losses) in teams.items():\n",
        "        pct = win_pct(wins, losses)\n",
        "        print(f\"{team}: {pct:.3f} ({classify(pct)})\")\n",
        "\n",
        "main()"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "FpRzTpLR4MVE",
        "outputId": "08cb43e9-1af0-49ea-e68d-127f347a9a1e"
      },
      "execution_count": null,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "Overwriting balance.py\n"
          ]
        }
      ]
    }
  ]
}