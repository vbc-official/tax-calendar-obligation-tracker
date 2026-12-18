<#
.SYNOPSIS
PowerShell runner for standalone skill repository tax-calendar-obligation-tracker.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/tax-calendar-obligation-tracker'
)

$ErrorActionPreference = 'Stop'
$SkillId = '026'
$SkillSlug = 'tax-calendar-obligation-tracker'
$RepoUrl = 'https://github.com/vbc-official/tax-calendar-obligation-tracker.git'

$RequiredInputs = @(
    @{ Field = 'Loại hình & quy mô DN'; Detail = 'Doanh nghiệp siêu nhỏ, nhỏ, vừa hay lớn; năm thành lập và ngành nghề kinh doanh chính.' },
    @{ Field = 'Doanh thu năm 2025'; Detail = 'Tổng doanh thu bán hàng và cung cấp dịch vụ năm 2025 để xác định kỳ khai GTGT/TNCN tháng hay quý.' },
    @{ Field = 'Năm tài chính áp dụng'; Detail = 'Năm dương lịch (01/01 - 31/12) hoặc năm tài chính lệch (ví dụ 01/04 - 31/03).' },
    @{ Field = 'Danh sách sắc thuế phát sinh'; Detail = 'GTGT, TNDN, TNCN, Thuế nhà thầu (NTNN), Thuế BVMT, Tài nguyên, TTĐB (nếu có).' }
)
$Checklist = @(
    'Bảng lịch nghĩa vụ thuế năm 2026 đầy đủ 12 tháng theo loại hình doanh nghiệp.',
    'Xác nhận kỳ kê khai GTGT và TNCN áp dụng ổn định cho năm 2026.',
    'Danh sách các mốc tạm nộp TNDN 80% và hạn quyết toán BCTC/TNDN/TNCN.',
    'Cơ chế cảnh báo T-7, T-3, T-1 ngày và phân công nhân sự ký số.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Lập lịch nghĩa vụ thuế năm 2026 (bỏ lệ phí môn bài NQ 198/2025)'
            Category = 'Thuế & Kế toán Doanh nghiệp 2026'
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
