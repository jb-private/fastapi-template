class ExampleError(Exception):
    """Base example error."""


class InvalidExampleName(ExampleError):
    pass


class ExampleNotFound(ExampleError):
    pass
