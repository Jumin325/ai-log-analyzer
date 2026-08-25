import os

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def analyze_with_ai(error_logs, warn_logs):

    logs = "\n".join(error_logs + warn_logs)

    prompt = f"""
다음은 서버 또는 애플리케이션에서 발생한 로그입니다.

로그를 분석하여 아래 형식으로 답변해주세요.

[장애 유형]
장애 유형을 간단하게 작성

[주요 오류]
중요한 오류 메시지를 정리

[추정 원인]
가능성이 높은 원인을 작성

[확인 사항]
사용자가 추가로 확인해야 할 사항 작성

[권장 조치]
문제를 해결하기 위한 조치 방법 작성

확실하지 않은 내용은 단정하지 말고 가능성으로 표현해주세요.

로그:
{logs}
"""

    response = client.responses.create(
        model="gpt-5.4-nano",
        input=prompt
    )

    return response.output_text
