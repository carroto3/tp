from adapter import ExternalLogger, LoggerAdapter
from bridge import ImageOutput, Monitor, Printer, TextOutput
from proxy import DatabaseProxy


def main():
    print("Proxy:")
    userDatabase = DatabaseProxy(False)
    adminDatabase = DatabaseProxy(True)
    userDatabase.query("SELECT * FROM users")
    adminDatabase.query("SELECT * FROM users")

    print("\nAdapter:")
    adapter = LoggerAdapter(ExternalLogger())
    adapter.log("тестовое сообщение")

    print("\nBridge:")
    monitor = Monitor()
    printer = Printer()
    TextOutput(monitor).render("Привет, мир!")
    TextOutput(printer).render("Привет, мир!")
    ImageOutput(monitor).render("101010101")


if __name__ == "__main__":
    main()
