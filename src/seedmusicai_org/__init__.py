HOMEPAGE = "https://seedmusicai.org"
DOCUMENTATION = "https://seedmusicai.org/docs"
PACKAGE = "seedmusicai-org"
REPOSITORY = "https://github.com/youram470-art/seedmusicai-org-python"
LOCAL_REPOSITORY = "/Users/mac/Documents/code/seedmusic"
CONTENT_PATH = "content/blog"
APP_PATH = "src/app"
FOCUS = "AI music generation, lyrics-to-song creation, voice cloning, and melody editing workflows"


def hello() -> str:
    return "hello from seedmusicai.org"


def get_site_info() -> dict:
    return {
        "name": "SeedMusic AI",
        "domain": "seedmusicai.org",
        "homepage": HOMEPAGE,
        "documentation": DOCUMENTATION,
        "package": PACKAGE,
        "repository": REPOSITORY,
        "local_repository": LOCAL_REPOSITORY,
        "content_path": CONTENT_PATH,
        "app_path": APP_PATH,
        "focus": FOCUS,
    }
