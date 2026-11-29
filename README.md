# news_information_final
Shows the user some news articles including its title, description, and link if the user wishes to pursue more.
# News Information

Displays a hundred news articles from a certain country to the user.

## The Problem

There's a lot of things going on around the world and sometimes it's hard to keep up. This program just takes some filters and displays a couple news articles from various sources.

## How It Works

The can input some filters which goes through the program and the program searches for news that follow the filters and displays it back to the user.

![System diagram](images/CS_193_System_Diagram.png)

## Tech Stack

- **Language:** Python
- **Libraries:** os, dotenv, pathlib, json, httpx, PySide6
- **External tools:** Mediastack API via APILayer

## Setup

- Clone this repository to your local machine and then cd into it.
- Go to https://apilayer.com/
- Log in then go to https://app.apilayer.com/api-details/mediastack
- Subscribe to its free plan and copy the apikey
- Move the .env.example to .env and then paste the apikey from mediastack into the .env file
- Run the command uv run src/run.py
- If uv is not recognized, download it

## Usage

![After running the uv command](images/uv_run_ss.png)
![After pressing the load button](images/after_loading.png)

## Roadmap

- [x] GUI Interface
- [x] Supporting filters from the user

## Author

Yin You, https://github.com/YinYCollege
