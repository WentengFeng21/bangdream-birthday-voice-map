import Foundation
import Vision
import AppKit

let args = CommandLine.arguments
guard args.count > 1 else { print("usage: vision_ocr img..."); exit(1) }
var out: [String: Any] = [:]
for path in args.dropFirst() {
    guard let img = NSImage(contentsOfFile: path), let tiff = img.tiffRepresentation, let rep = NSBitmapImageRep(data: tiff), let cg = rep.cgImage else { continue }
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.recognitionLanguages = ["zh-Hans","en-US"]
    req.usesLanguageCorrection = true
    let handler = VNImageRequestHandler(cgImage: cg, options: [:])
    do { try handler.perform([req]) } catch { continue }
    var items: [[String: Any]] = []
    let W = CGFloat(cg.width), H = CGFloat(cg.height)
    for obs in (req.results ?? []) {
        guard let cand = obs.topCandidates(1).first else { continue }
        let b = obs.boundingBox
        // convert to pixel coords, origin top-left
        let x0 = b.origin.x * W
        let x1 = (b.origin.x + b.size.width) * W
        let y0 = (1 - (b.origin.y + b.size.height)) * H
        let y1 = (1 - b.origin.y) * H
        items.append(["text": cand.string, "conf": Double(cand.confidence), "x0": Double(x0), "x1": Double(x1), "y0": Double(y0), "y1": Double(y1)])
    }
    out[path] = items
}
let data = try! JSONSerialization.data(withJSONObject: out, options: [])
print(String(data: data, encoding: .utf8)!)
