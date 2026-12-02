from conan import ConanFile
from conan.tools.files import copy, get, rm
import os, platform
import urllib.request, urllib.parse, json

required_conan_version = ">=2.32.0"


class CudaConan(ConanFile):
    name = "cuda"
    homepage = "https://developer.nvidia.com/cuda/toolkit"
    description = "CUDA Toolkit headers and redistributables required for Nabla"
    license = "CUDA Toolkit"
    topics = ("cuda")
    url = "https://github.com/Devsh-Graphics-Programming/conan-index"
    package_type = "shared-library"
    settings = "os", "arch", "compiler", "build_type"

    def source(self):
        with urllib.request.urlopen(self.conan_data["sources"][self.version]["url"]) as url:
            cuda_libs = json.loads(url.read().decode())
        cuda_base_url = "https://developer.download.nvidia.com/compute/cuda/redist/"

        os_key = "windows-x86_64" if platform.system() == "Windows" else "linux-x86_64"

        cccl_data = cuda_libs["cuda_cccl"][os_key]
        get(self, urllib.parse.urljoin(cuda_base_url, cccl_data["relative_path"]), sha256=cccl_data["sha256"], destination="cccl", strip_root=True)

        crt_data = cuda_libs["cuda_crt"][os_key]
        get(self, urllib.parse.urljoin(cuda_base_url, crt_data["relative_path"]), sha256=crt_data["sha256"], destination="crt", strip_root=True)

        cudart_data = cuda_libs["cuda_cudart"][os_key]
        get(self, urllib.parse.urljoin(cuda_base_url, cudart_data["relative_path"]), sha256=cudart_data["sha256"], destination="cudart", strip_root=True)

        nvcc_data = cuda_libs["cuda_nvcc"][os_key]
        get(self, urllib.parse.urljoin(cuda_base_url, nvcc_data["relative_path"]), sha256=nvcc_data["sha256"], destination="nvcc", strip_root=True)

        nvrtc_data = cuda_libs["cuda_nvrtc"][os_key]
        get(self, urllib.parse.urljoin(cuda_base_url, nvrtc_data["relative_path"]), sha256=nvrtc_data["sha256"], destination="nvrtc", strip_root=True)

        nvvm_data = cuda_libs["libnvvm"][os_key]
        get(self, urllib.parse.urljoin(cuda_base_url, nvvm_data["relative_path"]), sha256=nvvm_data["sha256"], destination="nvvm", strip_root=True)

    def package(self):
        copy(self, "LICENSE*", src=os.path.join(self.source_folder, "cccl"), dst=os.path.join(self.package_folder, "licenses", "cccl"))
        copy(self, "*", src=os.path.join(self.source_folder, "cccl", "include"), dst=os.path.join(self.package_folder, "include"))
        copy(self, "*", src=os.path.join(self.source_folder, "cccl", "lib"), dst=os.path.join(self.package_folder, "lib"))

        copy(self, "LICENSE*", src=os.path.join(self.source_folder, "crt"), dst=os.path.join(self.package_folder, "licenses", "crt"))
        copy(self, "*", src=os.path.join(self.source_folder, "crt", "include"), dst=os.path.join(self.package_folder, "include"))

        copy(self, "LICENSE*", src=os.path.join(self.source_folder, "cudart"), dst=os.path.join(self.package_folder, "licenses", "cudart"))
        copy(self, "*", src=os.path.join(self.source_folder, "cudart", "include"), dst=os.path.join(self.package_folder, "include"))
        copy(self, "*", src=os.path.join(self.source_folder, "cudart", "lib"), dst=os.path.join(self.package_folder, "lib"))
        copy(self, "*", src=os.path.join(self.source_folder, "cudart", "bin"), dst=os.path.join(self.package_folder, "bin"))

        copy(self, "LICENSE*", src=os.path.join(self.source_folder, "nvcc"), dst=os.path.join(self.package_folder, "licenses", "nvcc"))
        copy(self, "*", src=os.path.join(self.source_folder, "nvcc", "include"), dst=os.path.join(self.package_folder, "include"))
        copy(self, "*", src=os.path.join(self.source_folder, "nvcc", "bin"), dst=os.path.join(self.package_folder, "bin"))

        copy(self, "LICENSE*", src=os.path.join(self.source_folder, "nvrtc"), dst=os.path.join(self.package_folder, "licenses", "nvrtc"))
        copy(self, "*", src=os.path.join(self.source_folder, "nvrtc", "include"), dst=os.path.join(self.package_folder, "include"))
        copy(self, "*", src=os.path.join(self.source_folder, "nvrtc", "lib"), dst=os.path.join(self.package_folder, "lib"))
        copy(self, "*", src=os.path.join(self.source_folder, "nvrtc", "bin"), dst=os.path.join(self.package_folder, "bin"))

        copy(self, "LICENSE*", src=os.path.join(self.source_folder, "nvvm"), dst=os.path.join(self.package_folder, "licenses", "nvvm"))
        copy(self, "*", src=os.path.join(self.source_folder, "nvvm", "nvvm", "include"), dst=os.path.join(self.package_folder, "include"))
        copy(self, "*", src=os.path.join(self.source_folder, "nvvm", "nvvm", "lib"), dst=os.path.join(self.package_folder, "lib"))
        copy(self, "*", src=os.path.join(self.source_folder, "nvvm", "nvvm", "libdevice"), dst=os.path.join(self.package_folder, "libdevice"))
        copy(self, "*", src=os.path.join(self.source_folder, "nvvm", "nvvm", "bin"), dst=os.path.join(self.package_folder, "bin"))

        rm(self, "*_static.lib", os.path.join(self.package_folder, "lib"), recursive=True)

    def package_info(self):
        self.cpp_info.set_property("cmake_file_name", "cuda")
        self.cpp_info.set_property("cmake_target_name", "cuda::cuda-toolkit")
        self.cpp_info.bindirs = ["bin"]
        self.cpp_info.libdirs = ["lib", "libdevice"]
        self.cpp_info.includedirs = ["include"]
