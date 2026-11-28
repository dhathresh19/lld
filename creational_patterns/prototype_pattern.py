from __future__ import annotations

from abc import ABC, abstractmethod
import copy

class EmailTemplate(ABC):
    @abstractmethod
    def clone(self) -> "EmailTemplate":
        pass

    @abstractmethod
    def set_content(self, content: str) -> None:
        pass

    @abstractmethod
    def send(self, to: str) -> None:
        pass

class WelcomeTemplate(EmailTemplate):
    def __init__(self):
        self.subject = "Welcome to TUF"
        self.conent = "Hi there! Thanks for joining us"
        # simulate heavy initialization work
        self.template_tokens: list[str] = ["{name}", "{plan}", "{cta_link}"]
        # nested config that must be deep-copied safely
        self.style: dict[str, object] = {"font": "Inter", "size": 14}

    def clone(self) -> EmailTemplate:
        return copy.deepcopy(self)

    def set_content(self, content: str) -> None:
        self.conent = content

    def send(self, to: str) -> None:
        print(f"Sending Welcome email to {to} with subject {self.subject} and content {self.conent}")

class EmailTemplateRegistry:
    def __init__(self):
        self._templates: dict[str, EmailTemplate] = {}

    def register_template(self, key: str, template: EmailTemplate):
        self._templates[key] = template

    def get_template(self, key: str) -> EmailTemplate:
        return self._templates[key].clone()


if __name__ == "__main__":
    registry = EmailTemplateRegistry()
    registry.register_template(key="welcome", template=WelcomeTemplate())
    welcome_template1 = registry.get_template(key="welcome")
    welcome_template2 = registry.get_template(key="welcome")
    welcome_template1.set_content(content="Hello there")
    welcome_template1.send(to="abc.com")
    welcome_template2.send(to="bca.com")
