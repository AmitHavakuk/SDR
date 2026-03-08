find_package(PkgConfig)

PKG_CHECK_MODULES(PC_GR_AMOR gnuradio-Amor)

FIND_PATH(
    GR_AMOR_INCLUDE_DIRS
    NAMES gnuradio/Amor/api.h
    HINTS $ENV{AMOR_DIR}/include
        ${PC_AMOR_INCLUDEDIR}
    PATHS ${CMAKE_INSTALL_PREFIX}/include
          /usr/local/include
          /usr/include
)

FIND_LIBRARY(
    GR_AMOR_LIBRARIES
    NAMES gnuradio-Amor
    HINTS $ENV{AMOR_DIR}/lib
        ${PC_AMOR_LIBDIR}
    PATHS ${CMAKE_INSTALL_PREFIX}/lib
          ${CMAKE_INSTALL_PREFIX}/lib64
          /usr/local/lib
          /usr/local/lib64
          /usr/lib
          /usr/lib64
          )

include("${CMAKE_CURRENT_LIST_DIR}/gnuradio-AmorTarget.cmake")

INCLUDE(FindPackageHandleStandardArgs)
FIND_PACKAGE_HANDLE_STANDARD_ARGS(GR_AMOR DEFAULT_MSG GR_AMOR_LIBRARIES GR_AMOR_INCLUDE_DIRS)
MARK_AS_ADVANCED(GR_AMOR_LIBRARIES GR_AMOR_INCLUDE_DIRS)
