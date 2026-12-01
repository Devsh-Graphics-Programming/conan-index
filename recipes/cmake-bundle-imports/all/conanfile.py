from conan import ConanFile
from conan.tools.files import copy, get, rmdir
from conan.tools.scm import Version
import os

required_conan_version = ">=2.32.0"


class GitVersionTrackingConan(ConanFile):
    name = "cmake-bundle-imports"
    homepage = "https://github.com/Devsh-Graphics-Programming/cmake-bundle-imports"
    description = "Bundle CMake imported targets with install(EXPORT) for relocatable C and C++ SDKs"
    license = "Apache-2.0"
    topics = ("cmake")
    url = "https://github.com/Devsh-Graphics-Programming/conan-index"
    package_type = "build-scripts"
    settings = "os", "arch", "compiler", "build_type"

    def source(self):
        get(self, **self.conan_data["sources"][self.version], strip_root=True)

    def package(self):
        copy(self, "LICENSE*", src=self.source_folder, dst=os.path.join(self.package_folder, "licenses"))
        copy(self, "*.cmake", src=self.source_folder, dst=os.path.join(self.package_folder, "cmake-bundle-imports"))
        copy(self, "*.in", src=self.source_folder, dst=os.path.join(self.package_folder, "cmake-bundle-imports"))

    def package_info(self):
        self.cpp_info.set_property("cmake_file_name", "cmake-bundle-imports")
        self.cpp_info.set_property("cmake_target_name", "cmake-bundle-imports")
        self.cpp_info.set_property("pkg_config_name", "cmake-bundle-imports")
        self.cpp_info.bindirs = []
        self.cpp_info.libdirs = []
        self.cpp_info.includedirs = []
        self.cpp_info.builddirs = ["cmake-bundle-imports"]
