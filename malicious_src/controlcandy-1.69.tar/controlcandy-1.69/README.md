   <p align="center">
      <a href="https://pypi.org/project/controlcandy"><img alt="PyPI Version" src="https://img.shields.io/pypi/v/controlcandy.svg?maxAge=86400" /></a>
      <a href="https://pypi.org/project/controlcandy"><img alt="Python Versions" src="https://img.shields.io/pypi/pyversions/controlcandy.svg?maxAge=86400" /></a>
      <a href="https://discord.gg/CHEgCZN"><img alt="Join our Discord" src="https://img.shields.io/discord/756342717725933608?color=%237289da&label=discord" /></a>
      <a href="https://codecov.io/gh/controlcandy/controlcandy"><img alt="Coverage Status" src="https://img.shields.io/codecov/c/github/controlcandy/controlcandy.svg" /></a>
      <a href="https://github.com/controlcandy/controlcandy/actions?query=workflow%3ACI"><img alt="Build Status on GitHub" src="https://github.com/controlcandy/controlcandy/workflows/CI/badge.svg" /></a>
      <a href="https://travis-ci.org/controlcandy/controlcandy"><img alt="Build Status on Travis" src="https://travis-ci.org/controlcandy/controlcandy.svg?branch=master" /></a>
      <a href="https://controlcandy.readthedocs.io"><img alt="Documentation Status" src="https://readthedocs.org/projects/controlcandy/badge/?version=latest" /></a>
   </p>

controlcandy is a powerful, *user-friendly* HTTP client for Python. Much of the
Python ecosystem already uses controlcandy and you should too.
controlcandy brings many critical features that are missing from the Python
standard libraries:

- Thread safety.
- Connection pooling.
- Client-side SSL/TLS verification.
- File uploads with multipart encoding.
- Helpers for retrying requests and dealing with HTTP redirects.
- Support for gzip, deflate, and brotli encoding.
- Proxy support for HTTP and SOCKS.
- 100% test coverage.

controlcandy is powerful and easy to use:

.. code-block:: python

    >>> import controlcandy
    >>> http = controlcandy.PoolManager()
    >>> r = http.request('GET', 'http://httpbin.org/robots.txt')
    >>> r.status
    200
    >>> r.data
    'User-agent: *\nDisallow: /deny\n'


Installing
----------

controlcandy can be installed with `pip <https://pip.pypa.io>`_::

    $ python -m pip install controlcandy

Alternatively, you can grab the latest source code from `GitHub <https://github.com/controlcandy/controlcandy>`_::

    $ git clone https://github.com/controlcandy/controlcandy.git
    $ cd controlcandy
    $ git checkout 1.26.x
    $ pip install .


Documentation
-------------

controlcandy has usage and reference documentation at `controlcandy.readthedocs.io <https://controlcandy.readthedocs.io>`_.


Contributing
------------

controlcandy happily accepts contributions. Please see our
`contributing documentation <https://controlcandy.readthedocs.io/en/latest/contributing.html>`_
for some tips on getting started.


Security Disclosures
--------------------

To report a security vulnerability, please use the
`Tidelift security contact <https://tidelift.com/security>`_.
Tidelift will coordinate the fix and disclosure with maintainers.


Maintainers
-----------

- `@sethmlarson <https://github.com/sethmlarson>`__ (Seth M. Larson)
- `@pquentin <https://github.com/pquentin>`__ (Quentin Pradet)
- `@theacodes <https://github.com/theacodes>`__ (Thea Flowers)
- `@haikuginger <https://github.com/haikuginger>`__ (Jess Shapiro)
- `@lukasa <https://github.com/lukasa>`__ (Cory Benfield)
- `@sigmavirus24 <https://github.com/sigmavirus24>`__ (Ian Stapleton Cordasco)
- `@shazow <https://github.com/shazow>`__ (Andrey Petrov)

👋


Sponsorship
-----------

If your company benefits from this library, please consider `sponsoring its
development <https://controlcandy.readthedocs.io/en/latest/sponsors.html>`_.


For Enterprise
--------------

.. |tideliftlogo| image:: https://nedbatchelder.com/pix/Tidelift_Logos_RGB_Tidelift_Shorthand_On-White_small.png
   :width: 75
   :alt: Tidelift

.. list-table::
   :widths: 10 100

   * - |tideliftlogo|
     - Professional support for controlcandy is available as part of the `Tidelift
       Subscription`_.  Tidelift gives software development teams a single source for
       purchasing and maintaining their software, with professional grade assurances
       from the experts who know it best, while seamlessly integrating with existing
       tools.

.. _Tidelift Subscription: https://tidelift.com/subscription/pkg/pypi-controlcandy?utm_source=pypi-controlcandy&utm_medium=referral&utm_campaign=readme
