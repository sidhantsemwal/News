class DatabaseConfig:
    def __init__(self,host,port,dbname,user,password):
        self.host = host
        self.port = port
        self.dbname = dbname
        self.user = user
        self.password = password

    def get_async_url(self):
        return(f"postgresql+asyncpg://{self.user}:{self.password}"
               f"@{self.host}:{self.port}/{self.dbname}"
               )
