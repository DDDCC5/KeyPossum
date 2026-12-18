import CoreGraphics
import Darwin

enum TapCoverage {
    // The OS may grant only a subset of the events requested by tapCreate.
    private static let required: CGEventMask = {
        let types: [CGEventType] = [
            .keyDown, .keyUp, .flagsChanged, .mouseMoved, .scrollWheel,
            .leftMouseDown, .leftMouseUp, .leftMouseDragged,
            .rightMouseDown, .rightMouseUp, .rightMouseDragged,
            .otherMouseDown, .otherMouseUp, .otherMouseDragged
        ]
        let systemDefined = CGEventMask(1) << 14
        return types.reduce(systemDefined) { $0 | (CGEventMask(1) << $1.rawValue) }
    }()

    static func supportsCleaning(_ tap: CGEventTapInformation) -> Bool {
        tap.tappingProcess == getpid() && tap.enabled && tap.tapPoint == .cgSessionEventTap &&
            tap.options == .defaultTap && (tap.eventsOfInterest & required) == required
    }

    // KeyPossum installs one session tap. Check its effective mask once at startup.
    static func isReady() -> Bool {
        var count: UInt32 = 0
        guard CGGetEventTapList(0, nil, &count) == .success, count > 0, count <= 4096 else { return false }
        let capacity = count
        var taps = [CGEventTapInformation](repeating: CGEventTapInformation(), count: Int(capacity))
        guard CGGetEventTapList(capacity, &taps, &count) == .success, count <= capacity else { return false }
        return taps.prefix(Int(count)).contains(where: supportsCleaning)
    }
}
