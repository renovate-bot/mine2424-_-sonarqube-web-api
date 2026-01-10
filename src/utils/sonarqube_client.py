"""
SonarQube API クライアント
"""

from sonarqube import SonarQubeClient


def create_sonarqube_client(url: str, token: str) -> SonarQubeClient:
    """
    SonarQubeクライアントを作成

    Args:
        url: SonarQubeのURL
        token: アクセストークン

    Returns:
        SonarQubeClient: 初期化されたクライアント
    """
    return SonarQubeClient(sonarqube_url=url, token=token)
