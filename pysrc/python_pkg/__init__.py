from ._julia_session import spin_up

# This is a package-level Julia session, created on first import.
# It will need to be used to call Julia functions in the package.
# This is probably NOT a good use case, particularly if we want to be able to
# pass extra startup options to julia itself...
_JULIA = spin_up()
