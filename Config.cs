using System;
using System.Collections.Generic;
using System.Linq;

namespace arizonarptool;

public static class BuildInfo
{
    public const string Version = "v9bm-53dab6";
    private static readonly string[] TOPICS = { "core", "utils", "misc" };

public static IReadOnlyList<string> Head()
        => TOPICS.Take(2).ToArray();
}
// nzkb-92e2
