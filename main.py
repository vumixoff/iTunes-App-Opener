from config import APP_ID
from utils import set_app_user_model_id

set_app_user_model_id(APP_ID)

from app import App


if __name__ == "__main__":
    App().mainloop()
