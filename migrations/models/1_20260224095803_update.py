from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE "documents" ADD "analysis_results" JSONB;"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        ALTER TABLE "documents" DROP COLUMN "analysis_results";"""


MODELS_STATE = (
    "eJztmW1v2jAQx79KlFdUYlWbQldN0yQoTGUqMLWwTa2qyMQOWE3sNHbWoqrffbaTkEcYqc"
    "oKE28qer5L7n53tv9SnnWXQuSwwxbysTXTP2nPOgEuEj9yK3VNB56X2KWBg4mjXEHiM2Hc"
    "BxYXVhs4DAkTRMzysccxJcJKAseRRmoJR0ymiSkg+CFAJqdTxGfIFwu3d8KMCURPiMX/ev"
    "emjZEDM6liKN+t7Cafe8rWI/yrcpRvm5gWdQKXJM7enM8oWXhjwqV1igjyAUfy8dwPZPoy"
    "u6jOuKIw08QlTDEVA5ENAoenyl2TgUWJ5CeyYarAqXzLB+O48bFxdnLaOBMuKpOF5eNLWF"
    "5SexioCAxG+otaBxyEHgpjwu038plMqQDvfAb8cnqpkBxCkXgeYQxsFcPYkEBMBueNKLrg"
    "yXQQmXI54EazuYLZj9bV+UXrqia8DmQ1VAxzOOODaMkI1yTYBKTcGhUgRu67CfD46GgNgM"
    "JrKUC1lgUo3shRuAezEL9dDwflEFMhOZBjIgq8hdjidc3BjN9tJ9YVFGXVMmmXsQcnDa/W"
    "b/3Kcz2/HLYVBcr41FdPUQ9oC8byyLTvU5tfGibAun8EPjQLK9Sgy3yLS67h5i2AgKliJS"
    "uW9UWXSIdagSubVXLBLNZWXjEw8mLbdcuMx71OhWsmCDA8lDGvmci/3zb6ZzsglmSgqTfJ"
    "P40v+kZGVE3jyelBfvJUdauvHctHsmwTlOz3jljh2EVL9nwmMgcXRqGH8Y/t3Pa6qAEOiT"
    "OPOriC8ajX716PWv3vmbOg0xp15YqhrPOctXaaOx8WD9F+9kYXmvxXuxkOuvnGLfxGN7rM"
    "CQScmoQ+mgCmhi22xmAyp3jgwVc2Nhu5b+y7NjZKPumrjcXtD0Lu62qcdMxuCp2NKEWJJQ"
    "RRkeUiaDdhNtcRjc3lmrFZkIyMAx6wKhiTiH/HUJxsDgUQweItrF+rfDRqa0KKaLHC0Wpx"
    "SF3zfGohxgTmumZR13MQl2YbiIGAilXloV6nD8byPhiFPgjN58wZZqY4bkTNJR1ZruHLYt"
    "9AzEdH2l7Lb0LLj5mSzQUdr+wrNXwgPPb6fa/f9zJvK2TeXr//p40t6Hd58FbV7+mY3ZSc"
    "G9HvyBXaqwrHRcDbQNz4J4fNI/QAY4/UL7mNl1NMx+ynMZE0TBwCLi75gtOm1EGALNE2qb"
    "AczYmI2xTOqlpvfTHTHg4vM0dxuzfKYRz3292r2rGiK5wwD78Sqm9k76qsX/4AdR9zwA=="
)
