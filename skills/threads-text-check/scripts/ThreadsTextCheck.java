import java.nio.ByteBuffer;
import java.nio.charset.CharacterCodingException;
import java.nio.charset.StandardCharsets;
import java.util.regex.Pattern;

public class ThreadsTextCheck {
    private static final int LIMIT = 500;

    static int units(String text) {
        var matcher = Pattern.compile("\\X").matcher(text);
        int total = 0;
        while (matcher.find()) {
            String cluster = matcher.group();
            boolean emoji = cluster.codePoints().anyMatch(cp -> Character.isEmoji(cp) || cp == 0x20E3);
            total += emoji ? cluster.getBytes(StandardCharsets.UTF_8).length
                           : cluster.codePointCount(0, cluster.length());
        }
        return total;
    }

    static String status(String text, int count) {
        if (text.codePoints().allMatch(cp -> Character.isWhitespace(cp) || Character.isSpaceChar(cp))) {
            return "BLANK";
        }
        if (text.length() > 2 * LIMIT) return "UTF16_LIMIT";
        return count > LIMIT ? "OVER_LIMIT" : "OK";
    }

    public static void main(String[] args) throws java.io.IOException {
        String text;
        try {
            text = StandardCharsets.UTF_8.newDecoder().decode(ByteBuffer.wrap(System.in.readAllBytes())).toString();
        } catch (CharacterCodingException ex) {
            System.out.println("status=INVALID_UTF8");
            System.exit(1);
            return;
        }
        int count = units(text);
        String result = status(text, count);
        System.out.printf("status=%s units=%d limit=%d remaining=%d over=%d codePoints=%d utf16=%d%n",
                result, count, LIMIT, Math.max(0, LIMIT - count), Math.max(0, count - LIMIT),
                text.codePointCount(0, text.length()), text.length());
        if (!result.equals("OK")) System.exit(1);
    }
}
