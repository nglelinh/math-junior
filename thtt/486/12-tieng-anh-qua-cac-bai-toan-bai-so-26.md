---
layout: thtt_article
title: "Tiếng Anh qua các bài toán — Bài số 26 & Bài dịch số 24"
slug: 12-tieng-anh-qua-cac-bai-toan-bai-so-26
section: "Tiếng Anh qua các bài toán"
author: "Nguyễn Phú Hoàng Lan – Hồ Hải"
issue: 486
month: "12"
year: 2017
magazine_pages: "40"
pages: [42]
lang: vi
permalink: /thtt/486/12-tieng-anh-qua-cac-bai-toan-bai-so-26/
---

## Bài số 26

**Problem.** *Show that the graphs of cubic functions $f(x) = ax^3 + bx^2 + cx + d$ ($a \ne 0$) always have a point of symmetry.*

**Solution.** First, we see that the function $g(x) = ax^3 + cx$ is an odd function and therefore its graph $(C_1)$ has the origin as the point of symmetry. The graph $(C_2)$ of $h(x) = ax^3 + cx + d$ is received from $(C_1)$ by moving up or down depending on the sign of $d$. Therefore $(C_2)$ also has a point of symmetry.

Now we will make a change of variable to make the part $bx^2$ disappear. Notice that, changing variable means translating the graphs left or right and hence the fact that having a point of symmetry or not is unchanged. Now from the fact that the graph of the function of the form $h(x) = a'x^3 + c'x + d'$ has a point of symmetry, we see that the original graph does too.

More specifically, we have
$$a(x + r)^3 + b(x + r)^2 + \ldots = ax^3 + 3arx^2 + \ldots + bx^2 + \ldots$$
Therefore if we choose $r = -\dfrac{b}{3a}$ we can reduce $f(x) = ax^3 + bx^2 + cx + d$ ($a \ne 0$) to the form
$$h(x) = a'x^3 + c'x + d'.$$
Thus we can conclude that the graph of $f(x) = ax^3 + bx^2 + cx + d$ ($a \ne 0$) has a point of symmetry.

**Remark:** By this method we can also find the point of symmetry of the graph (how?).

### Từ vựng

- **cubic**: bậc 3
- **graph**: đồ thị
- **point of symmetry**: tâm đối xứng

*Nguyễn Phú Hoàng Lan (College of Science – Vietnam National University, Hanoi)*

## Bài dịch số 24

**Bài toán.** *Chứng minh hoặc bác bỏ mệnh đề: Hàm số $f(x) = \sin x^2$ là hàm tuần hoàn.*

*Chú ý.* Với bài toán này, chúng ta sẽ sử dụng kết quả sau về hàm tuần hoàn đã được đăng ở cùng chuyên mục trong số báo trước (TH&TT số 485, tháng 11 năm 2017): Cho $f: \mathbb{R} \to \mathbb{R}$ là hàm số tuần hoàn và có đạo hàm, khi đó:
(i) Hàm $f$ bị chặn, nghĩa là tồn tại $M$ sao cho $|f(x)| \le M, \forall x$;
(ii) Hàm $f'$ cũng là một hàm số tuần hoàn.

**Lời giải.** Chúng ta sẽ chỉ ra $f(x) = \sin x^2$ không phải là hàm tuần hoàn. Thật vậy, giả sử $f(x) = \sin x^2$ là hàm tuần hoàn. Từ (ii) ta thấy đạo hàm của nó $f'(x) = 2x\cos x^2$ là hàm tuần hoàn. Như vậy, theo (i) $f'(x) = 2x\cos x^2$ bị chặn. Nhưng điều này không đúng. Ta có thể thấy rằng bằng cách chọn dãy $x_n = \sqrt{2n\pi}$, thì dãy số tương ứng $f'(x_n) = 2\sqrt{2n\pi}\cos(2n\pi) = 2\sqrt{2n\pi}$ rõ ràng không bị chặn. Do đó hàm $f(x) = \sin x^2$ không phải là hàm tuần hoàn.

*Nhận xét (Hồ Hải, Hà Nội):* Hoan nghênh bạn Nguyễn Đặng Sơn, 12A, THPT Nam Sách, Nam Sách, Hải Dương đã có bài dịch tốt, gửi bài đến Tòa soạn sớm.
