// macOS Vision ile kare OCR. Kullanım: swift ocr.swift kare1.jpg kare2.jpg ...
// Çıktı: her satır JSON {"f":dosya,"t":metin,"x0","y0","x1","y1"} (0-1, sol üst köken)
import Foundation
import Vision
import AppKit

for path in CommandLine.arguments.dropFirst() {
    guard let img = NSImage(contentsOfFile: path),
          let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { continue }
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.recognitionLanguages = ["tr-TR", "en-US"]
    req.usesLanguageCorrection = false
    try? VNImageRequestHandler(cgImage: cg, options: [:]).perform([req])
    for obs in (req.results ?? []) {
        guard let c = obs.topCandidates(1).first else { continue }
        let b = obs.boundingBox
        let d: [String: Any] = ["f": path, "t": c.string,
            "x0": b.minX, "y0": 1 - b.maxY, "x1": b.maxX, "y1": 1 - b.minY]
        if let j = try? JSONSerialization.data(withJSONObject: d),
           let s = String(data: j, encoding: .utf8) { print(s) }
    }
}
