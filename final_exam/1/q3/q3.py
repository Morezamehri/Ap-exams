# q3.py

# ----------------------------
# استثناهای اختصاصی --- بهش دست نزن
# ----------------------------
class StateError(Exception):
    pass

class AssignmentError(Exception):
    pass


# ----------------------------
# کلاس پایه‌ی کاربر
# ----------------------------
class User:
    def __init__(self, name, employee_id, email):
        # TODO
        pass

    def get_profile(self):
        return {
            "name": self.name,
            "employee_id": self.employee_id,
            "email": self.email,
            "role": self.__class__.__name__,
        }


# ----------------------------
# کلاس های دیگر کاربر --- بهش دست نزن
# ----------------------------
class Staff(User):
    pass
class Supervisor(User):
    pass


# ----------------------------
# کلاس تسک
# ----------------------------
class Task:
    # متغیرهای سطح کلاس
    all_tasks = []
    _id_seq = 1

    # وضعیت‌ها (رشته‌ها مطابق صورت سؤال)
    NEW = "NEW"
    SUBMITTED = "SUBMITTED"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"

    def __init__(self, title, description, assignee):
        self._task_id = # TODO  # private
        Task._id_seq += # TODO

        self.title = title
        self.description = description
        self.status = # TODO
        self.assignee = assignee
        self.history = # TODO

        Task.all_tasks.append(self)
        self._log("Task created and assigned to {}".format(assignee.name))

    # --- متدهای سطح کلاس
    @classmethod
    def find_by_id(cls, task_id):
        for t in cls.all_tasks:
            if t._task_id == task_id:
                return t
        return None

    # --- متدهای نمونه
    def submit(self, # TODO
               ):
        """
        Parameters
        ----------
        output : str
            نتیجه/خروجی کاری که کارمند انجام داده.
        caller : User
            کسی که متد submit را صدا می‌زند (باید همان assignee و از نوع Staff باشد).
        """
        # فقط اگر caller همان assignee باشد و وضعیت NEW یا REJECTED باشد
        if not isinstance(caller, Staff):
            raise # TODO
        if caller is not self.assignee:
            raise # TODO
        if self.status not in (Task.NEW, Task.REJECTED):
            raise # TODO

        self.status = # TODO
        self._log("Submitted by {}".format(caller.name), extra={"output": output})

    def get_history(self):
        return list(self.history)

    # --- متد خصوصی
    def _log(self, msg, extra=None):
        entry = {
            "msg": msg,
            "status": self.status,
        }
        if extra:
            # TODO
        self.history.append(entry)

    def __repr__(self):
        return "<Task#{} '{}' [{}] -> {}>".format(
            self._task_id, self.title, self.status, self.assignee.name
        )


# ----------------------------
# نقش‌ها (زیرکلاس‌های User)
# ----------------------------
class Supervisor(User):
    def create_task(self, title, desc, assignee):
        # PermissionError برای اقدام خارج از نقش
        if not isinstance(self, Supervisor):
            raise # TODO
        task = # TODO
        task._log("Created by supervisor {}".format(self.name))
        return task

    def review(self, task, note=None):
        if not isinstance(self, Supervisor):
            raise # TODO
        if task.status != Task.SUBMITTED:
            raise # TODO
        task._log("Reviewed by {}".format(self.name), extra={"note": note or ""})

    def finalize(self, task, approved, note=None):
        if not isinstance(self, Supervisor):
            raise # TODO
        if # TODO:
            raise StateError("Cannot finalize while status is {}.".format(task.status))
        task.status = # TODO
        task._log(
            "Finalized by {}".format(self.name),
            extra={"approved": bool(approved), "note": note or ""},
        )


class Staff(User):
    def my_tasks(self):
        return [t for t in Task.all_tasks if t.assignee is self]

    def work(self, task, note=None):
        if # TODO:
            raise AssignmentError("This task is not assigned to you.")
        if task.status not in (Task.NEW, Task.REJECTED):
            raise StateError("Cannot work while status is {}.".format(task.status))
        task._log("Work note by {}".format(self.name), extra={"note": note or ""})

    def submit_task(self, task, output):
        if task.assignee is not self:
            raise # TODO
        task.#TODO
