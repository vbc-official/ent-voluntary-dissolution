<#
.SYNOPSIS
PowerShell runner for standalone skill repository ent-voluntary-dissolution.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal', 'Playbook')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ent-voluntary-dissolution'
)

$ErrorActionPreference = 'Stop'
$SkillId = '015'
$SkillSlug = 'ent-voluntary-dissolution'
$RepoUrl = 'https://github.com/vbc-official/ent-voluntary-dissolution.git'

$RequiredInputs = @(
    @{ Field = 'Tình trạng pháp lý & Đơn vị phụ thuộc'; Detail = 'Mã số doanh nghiệp, danh sách Chi nhánh/VPĐD/Địa điểm kinh doanh cần chấm dứt trước.' },
    @{ Field = 'Tình trạng thuế & Hóa đơn'; Detail = 'Báo cáo tài chính đến thời điểm giải thể, tình hình sử dụng hóa đơn, nợ thuế và lịch sử quyết toán thuế.' },
    @{ Field = 'Danh sách chủ nợ & Người lao động'; Detail = 'Bảng kê các khoản nợ lương, BHXH, nợ đối tác và phương án thanh toán dứt điểm 100% công nợ.' },
    @{ Field = 'Thông tin Con dấu & Tài khoản'; Detail = 'Thông tin con dấu (công an cấp hay tự khắc) và số tài khoản ngân hàng cần tất toán.' }
)
$Checklist = @(
    'Nghị quyết/Quyết định giải thể và Biên bản họp thông qua phương án thanh lý.',
    'Hồ sơ thông báo giải thể (Bước 1) và Hồ sơ đăng ký giải thể (Bước 2) nộp Phòng ĐKKD.',
    'Bộ hồ sơ khóa mã số thuế, quyết toán thuế giải thể và hủy hóa đơn nộp Cơ quan Thuế.',
    'Báo cáo thanh lý tài sản và Danh sách xác nhận đã thanh toán hết công nợ, lao động.'
)

$WorkflowSteps = @(
    @{ Step = 'Chấm dứt đơn vị phụ thuộc và thông qua Nghị quyết giải thể'; Actions = @('Thực hiện thủ tục chấm dứt hoạt động toàn bộ Chi nhánh, Văn phòng đại diện và Địa điểm kinh doanh trước khi giải thể công ty mẹ.', 'Tổ chức họp Chủ sở hữu / HĐTV / ĐHĐCĐ thông qua Nghị quyết/Quyết định giải thể và phương án thanh lý tài sản, thanh toán nợ.') },
    @{ Step = 'Thông báo giải thể lần 1 tại Phòng ĐKKD và công bố công khai'; Actions = @('Trong 07 ngày làm việc kể từ ngày thông qua quyết định giải thể, gửi Thông báo giải thể kèm Nghị quyết/Quyết định và Biên bản họp đến Phòng ĐKKD.', 'Niêm yết công khai quyết định giải thể tại trụ sở chính, chi nhánh và thông báo cho các chủ nợ, người lao động (nếu có nợ chưa thanh toán, gửi phương án giải quyết nợ trong 7 ngày làm việc).') },
    @{ Step = 'Thanh lý tài sản, chốt BHXH và khóa mã số thuế tại Cơ quan Thuế'; Actions = @('Thanh toán hết các khoản nợ theo thứ tự ưu tiên luật định (lương/BHXH -> nợ thuế -> các khoản nợ khác).', 'Nộp hồ sơ chấm dứt hiệu lực mã số thuế (Mẫu 24/ĐK-TCT), nộp báo cáo tài chính, quyết toán thuế giải thể, hủy hóa đơn chưa sử dụng và nhận Thông báo đóng mã số thuế.') },
    @{ Step = 'Trả con dấu (nếu thuộc diện công an cấp) và tất toán tài khoản'; Actions = @('Nếu con dấu do Cơ quan Công an cấp (trước 01/07/2015), nộp trả con dấu và lấy Giấy chứng nhận đã thu hồi con dấu.', 'Tất toán các tài khoản ngân hàng của doanh nghiệp (sau khi đã hoàn tất nộp thuế).') },
    @{ Step = 'Nộp hồ sơ giải thể lần 2 để xóa tên doanh nghiệp'; Actions = @('Trong 05 ngày làm việc kể từ ngày thanh toán hết các khoản nợ và có xác nhận đóng mã số thuế, nộp hồ sơ đăng ký giải thể (Báo cáo thanh lý tài sản, danh sách chủ nợ và số nợ đã thanh toán).', 'Nhận Thông báo giải thể / xóa tên doanh nghiệp khỏi Cơ sở dữ liệu quốc gia về đăng ký doanh nghiệp.') }
)
$Rules = @(
    'Điều kiện tiên quyết để giải thể: Doanh nghiệp chỉ được giải thể khi bảo đảm thanh toán hết các khoản nợ, nghĩa vụ tài sản khác và không trong quá trình giải quyết tranh chấp tại Tòa án hoặc Trọng tài.',
    'Thứ tự ưu tiên thanh toán nợ (Điều 54/208 LDN): (1) Nợ lương, trợ cấp thôi việc, BHXH, BHYT, BHTN và quyền lợi khác của người lao động; (2) Nợ thuế; (3) Các khoản nợ khác.',
    'Quy tắc thời hạn tự động: Sau 180 ngày kể từ ngày nhận quyết định giải thể mà Phòng ĐKKD không nhận được hồ sơ giải thể hoặc phản đối của bên liên quan (và cơ quan thuế đã xác nhận hoàn thành nghĩa vụ thuế), cơ quan ĐKKD cập nhật tình trạng giải thể theo quy định.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Giải thể doanh nghiệp tự nguyện và khóa mã số thuế'
            Category = 'Pháp lý Doanh nghiệp & Đăng ký Kinh doanh'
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
    'Playbook' {
        Write-Output "Playbook for $SkillSlug ($SkillId)"
        for ($i = 0; $i -lt $WorkflowSteps.Count; $i++) {
            Write-Output ("{0}. {1}" -f ($i + 1), $WorkflowSteps[$i].Step)
            foreach ($act in $WorkflowSteps[$i].Actions) { Write-Output "   - $act" }
        }
        Write-Output "Rules:"
        foreach ($r in $Rules) { Write-Output "  * $r" }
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
