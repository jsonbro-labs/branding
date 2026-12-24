// Turns a line of text into an SVG path, so no brand file depends on an
// installed font. macOS only (Core Text). Units are 1000 per em, the baseline
// is y = 0 and y grows downwards.
//
//   swift scripts/outline-text.swift <font.ttf> <weight> <width> <tracking> <text>
//
// Prints: <advance width> <TAB> <path data>
import CoreText
import Foundation

let a = CommandLine.arguments
guard a.count == 6, let weight = Double(a[2]), let width = Double(a[3]), let tracking = Double(a[4]) else {
    FileHandle.standardError.write("usage: outline-text.swift font weight width tracking text\n".data(using: .utf8)!)
    exit(2)
}
func tag(_ s: String) -> NSNumber { NSNumber(value: s.utf8.reduce(UInt32(0)) { $0 << 8 | UInt32($1) }) }

guard let found = CTFontManagerCreateFontDescriptorsFromURL(URL(fileURLWithPath: a[1]) as CFURL) as? [CTFontDescriptor],
      let base = found.first else {
    FileHandle.standardError.write("cannot read font \(a[1])\n".data(using: .utf8)!)
    exit(1)
}
let axes = [kCTFontVariationAttribute: [tag("wght"): weight, tag("wdth"): width]] as CFDictionary
let font = CTFontCreateWithFontDescriptor(CTFontDescriptorCreateCopyWithAttributes(base, axes), 1000, nil)
let line = CTLineCreateWithAttributedString(NSAttributedString(string: a[5], attributes: [
    NSAttributedString.Key(kCTFontAttributeName as String): font,
    NSAttributedString.Key(kCTKernAttributeName as String): tracking,
]))

func n(_ v: CGFloat) -> String {
    let r = (v * 10).rounded() / 10
    return r == r.rounded() ? String(Int(r)) : String(Double(r))
}
var d = ""
for run in CTLineGetGlyphRuns(line) as! [CTRun] {
    let count = CTRunGetGlyphCount(run)
    var glyphs = [CGGlyph](repeating: 0, count: count)
    var at = [CGPoint](repeating: .zero, count: count)
    CTRunGetGlyphs(run, CFRange(location: 0, length: 0), &glyphs)
    CTRunGetPositions(run, CFRange(location: 0, length: 0), &at)
    for i in 0..<count {
        guard let path = CTFontCreatePathForGlyph(font, glyphs[i], nil) else { continue }
        let o = at[i]
        func p(_ q: CGPoint) -> String { "\(n(q.x + o.x)) \(n(-(q.y + o.y)))" }
        path.applyWithBlock { e in
            let q = e.pointee.points
            switch e.pointee.type {
            case .moveToPoint: d += "M" + p(q[0])
            case .addLineToPoint: d += "L" + p(q[0])
            case .addQuadCurveToPoint: d += "Q" + p(q[0]) + " " + p(q[1])
            case .addCurveToPoint: d += "C" + p(q[0]) + " " + p(q[1]) + " " + p(q[2])
            case .closeSubpath: d += "Z"
            @unknown default: break
            }
        }
    }
}
print("\(n(CTLineGetTypographicBounds(line, nil, nil, nil) - tracking))\t\(d)")
