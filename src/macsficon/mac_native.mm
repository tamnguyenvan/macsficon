#import <Cocoa/Cocoa.h>
#include <string>

NSData* nsimageToPngData(NSImage* image) {
    NSBitmapImageRep* rep = [[NSBitmapImageRep alloc] initWithData:[image TIFFRepresentation]];
    return [rep representationUsingType:NSBitmapImageFileTypePNG properties:@{}];
}

std::string getSFSymbolPNG(const char* symbolName, double pointSize) {
    @autoreleasepool {
        NSString* name = [NSString stringWithUTF8String:symbolName];
        NSImage* image = [NSImage imageWithSystemSymbolName:name accessibilityDescription:nil];
        if (!image) return "";

        NSImageSymbolConfiguration* config = [NSImageSymbolConfiguration configurationWithPointSize:pointSize weight:NSFontWeightRegular scale:NSImageSymbolScaleMedium];
        image = [image imageWithSymbolConfiguration:config];

        NSData* pngData = nsimageToPngData(image);
        if (!pngData) return "";

        return std::string((const char*)[pngData bytes], [pngData length]);
    }
}
