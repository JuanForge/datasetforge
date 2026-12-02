#[unsafe(no_mangle)]
pub extern "C" fn compare(
    a: *const u8,
    b: *const u8,
    len: usize,
) -> u32 {
    if a.is_null() || b.is_null() || len % 8 != 0 {
        eprintln!("Memory error: invalid pointer and/or len not a multiple of 8.");
        std::process::abort();
    }
    
    let a = unsafe { std::slice::from_raw_parts(a, len) };
    let b = unsafe { std::slice::from_raw_parts(b, len) };
    
    let mut distance = 0u32;
    
    for (x, y) in a.chunks_exact(8).zip(b.chunks_exact(8)) {
        let x = u64::from_be_bytes(x.try_into().unwrap());
        let y = u64::from_be_bytes(y.try_into().unwrap());
        
        // distance += (x ^ y).count_ones();
        distance = distance.checked_add((x ^ y).count_ones())
            .expect("Distance overflow");
    }
    
    distance
}