# test_q3
import pytest
from q3 import Supervisor, Staff, Task, StateError, AssignmentError


def setup_users():
    # برای هر تست، محیط را ریست می‌کنیم
    Task.all_tasks.clear()
    sup = Supervisor("Admin", "S-001", "admin@example.com")
    alice = Staff("Alice", "E-101", "alice@example.com")
    bob = Staff("Bob", "E-102", "bob@example.com")
    return sup, alice, bob

# ابتدای فایل تست (مثلاً زیر importها)
def status_str(s):
    """
    اگر s از نوع Enum بود، مقدار رشته‌ای آن را برگرداند (s.value).
    در غیر این صورت، خودش را به str تبدیل کند.
    """
    try:
        return s.value  # Enum-like
    except AttributeError:
        return str(s)




# ۲. تسک تازه‌ساخته‌شده باید وضعیت NEW داشته باشد و به کارمند درست تخصیص داده شود
def test_create_task_sets_new_status():
    sup, alice, _ = setup_users()
    t = sup.create_task("title", "desc", alice)
    assert status_str(t.status) == "NEW"
    assert t.assignee == alice


# ۳. متد my_tasks باید همه‌ی تسک‌های کارمند را برگرداند
def test_staff_my_tasks():
    sup, alice, _ = setup_users()
    t = sup.create_task("title", "desc", alice)
    assert t in alice.my_tasks()

# ۴. کارمند روی تسک NEW می‌تواند work انجام دهد و یادداشت در history ثبت شود
def test_work_on_new_task():
    sup, alice, _ = setup_users()
    t = sup.create_task("t", "d", alice)

    before_len = len(t.history)
    alice.work(t, note="start work")

    # ۱) یک ورودی جدید به history اضافه شده باشد
    assert len(t.history) >= before_len + 1

    # ۲) وضعیت تسک هنوز NEW است (work نباید وضعیت را عوض کند)
    assert status_str(t.status) == "NEW"


# ۵. وقتی کارمند تسک را submit کند، وضعیت باید SUBMITTED شود
def test_submit_changes_status_to_submitted():
    sup, alice, _ = setup_users()
    t = sup.create_task("t", "d", alice)
    alice.submit_task(t, output="done")
    assert status_str(t.status) == "SUBMITTED"


# ۶. اگر کارمند دیگری غیر از assignee بخواهد submit کند، باید AssignmentError رخ دهد
def test_submit_not_assignee_raises():
    sup, alice, bob = setup_users()
    t = sup.create_task("t", "d", alice)
    with pytest.raises(AssignmentError):
        bob.submit_task(t, output="x")

# ۷. ناظر فقط روی SUBMITTED می‌تواند review کند، در غیر این صورت StateError
def test_review_only_on_submitted():
    sup, alice, _ = setup_users()
    t = sup.create_task("t", "d", alice)
    # وضعیت NEW است، باید خطا دهد
    with pytest.raises(StateError):
        sup.review(t, note="check")

# ۸. finalize با approved=True باید وضعیت را APPROVED کند
def test_finalize_approved_sets_status():
    sup, alice, _ = setup_users()
    t = sup.create_task("t", "d", alice)
    alice.submit_task(t, "output")
    sup.finalize(t, approved=True)
    assert status_str(t.status) == "APPROVED"

# ۹. finalize با approved=False باید وضعیت را REJECTED کند
def test_finalize_rejected_sets_status():
    sup, alice, _ = setup_users()
    t = sup.create_task("t", "d", alice)
    alice.submit_task(t, "out")
    sup.finalize(t, approved=False)
    assert status_str(t.status) == "REJECTED"

# ۱۰. اگر بعد از finalize دوباره finalize فراخوانی شود، باید StateError بدهد
def test_finalize_after_finalized_raises():
    sup, alice, _ = setup_users()
    t = sup.create_task("t", "d", alice)
    alice.submit_task(t, "out")
    sup.finalize(t, True)
    with pytest.raises(StateError):
        sup.finalize(t, False)


# ۱۱. کارمند نمی‌تواند روی تسک SUBMITTED کار کند (باید StateError بدهد)
def test_work_on_submitted_task_raises():
    sup, alice, _ = setup_users()
    t = sup.create_task("t", "d", alice)
    alice.submit_task(t, "output")
    with pytest.raises(StateError):
        alice.work(t, note="extra work")

# ۱۲. کارمند فقط روی تسک خودش می‌تواند work بزند؛ روی تسک دیگری باید AssignmentError بدهد
def test_work_on_other_staff_task_raises():
    sup, alice, bob = setup_users()
    t = sup.create_task("t", "d", alice)
    with pytest.raises(AssignmentError):
        bob.work(t, note="stealing work")

# تست ۱۳:
# سناریو: ناظر روی تسک REJECTED حق review ندارد (StateError)؛
#         بعد از اینکه کارمند دوباره submit کرد، finalize مجاز است و باید APPROVED شود.
def test_cannot_review_rejected_then_resubmit_and_finalize():
    sup, alice, _ = setup_users()
    t = sup.create_task("t", "d", alice)
    alice.submit_task(t, "v1")
    sup.finalize(t, approved=False, note="needs fixes")
    # حالا REJECTED است؛ review باید خطا بدهد
    with pytest.raises(StateError):
        sup.review(t, note="still checking")
    # کارمند اصلاح می‌کند و دوباره ارسال می‌کند
    alice.work(t, note="fixed")
    alice.submit_task(t, "v2")
    # حالا finalize باید مجاز باشد و وضعیت APPROVED شود
    sup.finalize(t, approved=True, note="ok now")
    assert status_str(t.status) == "APPROVED"



# تست 14:
# سناریو: submit باید فقط توسط Staff و فقط همان assignee انجام شود:
#         - اگر Supervisor سعی کند مستقیم task.submit را صدا بزند → PermissionError
#         - اگر Staff دیگری غیر از assignee submit کند → AssignmentError
def test_submit_role_and_ownership_enforced():
    sup, alice, bob = setup_users()
    t = sup.create_task("t", "d", alice)
    # ۱) ناظر اجازه‌ی submit ندارد (PermissionError از داخل Task.submit)
    with pytest.raises(PermissionError):
        t.submit(output="x", caller=sup)
    # ۲) کارمند غیرمرتبط اجازه‌ی submit ندارد (AssignmentError)
    with pytest.raises(AssignmentError):
        bob.submit_task(t, output="x")
    # ۳) تنها assignee می‌تواند submit کند
    alice.submit_task(t, output="ok")
    assert status_str(t.status) == "SUBMITTED"


