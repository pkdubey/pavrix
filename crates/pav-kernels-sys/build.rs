fn main() {
    println!("cargo:rerun-if-changed=../../cpp/kernels/common/dispatch.h");
}
