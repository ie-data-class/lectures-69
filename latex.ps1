function Compile-LaTeXDocument {
    param (
        [Parameter(Mandatory = $true)]
        [string]$Folder,

        [Parameter(Mandatory = $true)]
        [string]$Stem,

        [int]$Passes = 2
    )

    # Remove leading underscore from stem for the output filename
    $cleanStem = $Stem.TrimStart('_')

    # Define build targets: Key = suffix, Value = latex code preamble
    $targets = @(
        @{ Suffix = "student"; Code = "\def\studentflag{1}\input{$Stem}" },
        @{ Suffix = "solution"; Code = "\input{$Stem}" }
    )

    foreach ($target in $targets) {
        $jobName = "${cleanStem}_$($target.Suffix)"

        # Compile from the document's own folder so relative paths
        # (img/..., ../../*.sty) resolve the same way as in LaTeX Workshop
        Push-Location $Folder
        try {
            # Run pdflatex for the specified number of passes (to resolve references)
            1..$Passes | ForEach-Object {
                pdflatex -jobname "$jobName" "$($target.Code)"
            }
        }
        finally {
            Pop-Location
        }
    }
}

# One line per session note (comment out the ones you do not need to rebuild)
Compile-LaTeXDocument -Folder "lectures/T02_M1_S1" -Stem "_summarizing"
