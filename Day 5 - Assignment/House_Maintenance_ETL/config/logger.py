import logging 

logging.basicConfig(

    filename="logs/etl.log",
    level=logging.INFO,
    # format of log message
    format="%(asctime)s - %(levelname)s - %(message)s" 
)

# create logger object
logger = logging.getLogger(__name__)
