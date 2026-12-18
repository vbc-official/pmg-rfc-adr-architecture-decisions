<#
.SYNOPSIS
PowerShell runner for standalone skill repository pmg-rfc-adr-architecture-decisions.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/pmg-rfc-adr-architecture-decisions'
)

$ErrorActionPreference = 'Stop'
$SkillId = '258'
$SkillSlug = 'pmg-rfc-adr-architecture-decisions'
$RepoUrl = 'https://github.com/vbc-official/pmg-rfc-adr-architecture-decisions.git'

$RequiredInputs = @(
    @{ Field = 'Problem & Decision Scope'; Detail = 'What technical or product constraint triggered this proposal and what systems are affected.' },
    @{ Field = 'Proposed Solution & Alternatives'; Detail = 'Recommended approach plus at least 1 to 2 alternative options considered.' },
    @{ Field = 'Constraints & Scale Targets'; Detail = 'Expected QPS, data volume, SLA/latency budgets, compliance rules, and team skill constraints.' },
    @{ Field = 'Reviewers & Decision Deadline'; Detail = 'Named approvers, consulted teams, and the target date for locking the decision.' }
)
$Checklist = @(
    'Structured RFC document with Context, Evaluation Criteria, Options Matrix, and Rollback Plan.',
    'Time-boxed async review summary with resolved blocking comments.',
    'Numbered, immutable ADR (`ADR-XXXX`) committed to version control with Status and Consequences.',
    'Updated links between PRD, RFC, ADR, and implementation epic.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Writing Clear RFCs and Architecture Decision Records (ADRs)'
            Category = 'Product Management & Agile'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
