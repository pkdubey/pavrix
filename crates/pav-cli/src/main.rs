//! Pavrix Developer CLI (`pavrix`).

pub mod commands;
pub mod config;

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let cmd = args.get(1).map(String::as_str).unwrap_or("help");
    match cmd {
        "init" => commands::init::run(),
        "tokenizer" => commands::tokenizer::run(),
        "train" => commands::train::run(),
        "serve" => commands::serve::run(),
        "voice" => commands::voice::run(),
        "eval" => commands::eval::run(),
        "bench" => commands::bench::run(),
        _ => println!("Pavrix CLI v0.0.1-pre-alpha — commands: init, tokenizer, train, serve, voice, eval, bench"),
    }
}
