from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE "documents" ALTER COLUMN "file_type" TYPE VARCHAR(100) USING "file_type"::VARCHAR(100);"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE "documents" ALTER COLUMN "file_type" TYPE VARCHAR(50) USING "file_type"::VARCHAR(50);"""


MODELS_STATE = (
    "eJztmW1v2jAQx79KlFdUYlWb0q6apklQmMpUytTCNrWqIhM7YNWx09hZi6p+99lOQh54GK"
    "maFSbeIDjfJXe/u9h/lGfTYxARvt9EAXYm5ifj2aTAQ/JLYaVumMD3U7syCDAi2hWkPiMu"
    "AuAIaXUB4UiaIOJOgH2BGZVWGhKijMyRjpiOU1NI8UOIbMHGSExQIBdu76QZU4ieEE9++v"
    "e2ixGBuVQxVPfWdltMfW3rUvFVO6q7jWyHkdCjqbM/FRNGZ96YCmUdI4oCIJC6vAhClb7K"
    "Lq4zqSjKNHWJUszEQOSCkIhMuWsycBhV/GQ2XBc4Vnf5YB02PjZOj04ap9JFZzKzfHyJyk"
    "trjwI1gcuB+aLXgQCRh8aYcvuNAq5SmoN3NgHBYnqZkAJCmXgRYQJsFcPEkEJMB+eNKHrg"
    "ySaIjoUacOv4eAWzH82rs/PmVU167alqmBzmaMYv4yUrWlNgU5Dq0SgBMXbfToCHBwdrAJ"
    "ReSwHqtTxAeUeBomcwD/Hbdf9yMcRMSAHkkMoCbyF2RN0gmIu7zcS6gqKqWiXtcf5AsvBq"
    "veavItezi35LU2BcjAN9FX2BlmSstkz3PvPwK8MIOPePIID23Aqz2DLf+SXP8ooWQMFYs1"
    "IVq/riQ6TNnNBTzVpwwMzWVh4xMPbim3XKDIfddoljJgwx3Fcxr5nIv5825mc3pI5iYOg7"
    "qY/GF7OSEdXTeHSyV5w8Xd3qY8cJkCrbBgue97ZcEdhDS575XGQBLoxD95Mvm/nYm7IG2K"
    "dkGndwBeNBt9e5HjR733N7Qbs56KgVS1unBWvtpLA/zC5i/OwOzg3107jpX3aKjZv5DW5M"
    "lRMIBbMpe7QBzAxbYk3A5Hbx0IevbGw+ctfYd21snHzaVxfL0x9E3NfVONmY7RQ6lShFhS"
    "UCUZLlLGg7YVaiGrkAIuRlSKYR/w6j3NwIAxDB+YPYvNb5GMw1pBoxEpFj1JKQuuEHzEGc"
    "S9J1w2GeT5BQZhfImYAaVum5XqcT1vJGWHN9kLKPTDnmttxxZM0LOrJcxi+KfQM9H+9qOz"
    "lfhZwfcq2c56S8tq+U8aH02En4nYTfKb2NUHo7Cf+fNnZOwquNt6yEz8Zsp+qsRMIjT2qv"
    "MhxnAW8DsfK3DtUj9AHnjyxYcBovp5iN2U1jKmm43AQ8vOAlTosxggBdom0yYQWaIxlXFc"
    "6yWm99MdPq9y9yW3GrOyhgHPZaHfkfU9OVTlhELwr1a7J3VdYvfwAmR3RE"
)
