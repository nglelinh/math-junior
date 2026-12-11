---
layout: thtt_article
title: "Sử dụng sáng tạo máy tính điện tử bỏ túi"
slug: "09-su-dung-sang-tao-may-tinh-dien-tu-bo-tui"
section: "Tính toán cách nào?"
author: "Nguyễn Phước (GV THCS Hương Long, Thừa Thiên – Huế)"
issue: 375
month: "09"
year: 2008
magazine_pages: "13, 15"
pages: "13, 15"
lang: vi
permalink: /thtt/375/09-su-dung-sang-tao-may-tinh-dien-tu-bo-tui/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/375/photos/muc-tinh-toan-cach-nao.webp' | relative_url }}" alt="Chuyên mục Tính toán cách nào?">
</figure>

Khi nghiên cứu phần hướng dẫn sử dụng bất kì máy tính điện tử bỏ túi (MTĐTBT) nào, ta cũng cần nắm được chức năng các phím và một số phần mềm đã cài đặt sẵn trong máy. Các phần mềm đó không thể giúp học sinh giải quyết trọn vẹn được công việc của mình khi học toán, vì vậy trong quá trình học đòi hỏi học sinh phải vận dụng sáng tạo kiến thức toán học để tăng hiệu quả sử dụng máy tính bỏ túi. Sau đây là một số vận dụng cho máy tính *fx-570* (được sử dụng trong các kì thi Tốt nghiệp THPT và kì thi tuyển sinh vào Đại học).

## 1. Tìm ƯCLN và BCNN của các số

Trước hết ta nhắc lại một tính chất quen thuộc:

Nếu $\dfrac{a}{b} = \dfrac{c}{d}$ và phân số $\dfrac{c}{d}$ tối giản thì:
- a) $\text{ƯCLN}(a; b) = a : c \; (= b : d)$.
- b) $\text{BCNN}(a; b) = \dfrac{a \cdot b}{\text{ƯCLN}(a; b)}$.

Dựa vào đó, ta có thể tìm $\text{ƯCLN}(a; b)$ nhờ MTĐTBT như sau:
- *Bước 1.* Rút gọn phân số $\dfrac{a}{b}$ để được phân số tối giản $\dfrac{c}{d}$.
- *Bước 2.* Tìm $c$ bằng cách nhân phân số $\dfrac{c}{d}$ với mẫu số $d$ của nó.
- *Bước 3.* Kết luận: $\text{ƯCLN}(a; b) = a : c$.

Tương tự, $\text{BCNN}(a; b)$ được tìm bằng cách tìm $\text{ƯCLN}(a; b)$ rồi lấy $\dfrac{a \cdot b}{\text{ƯCLN}(a; b)}$.

**Thí dụ 1.** *Tìm $\text{ƯCLN}(5472; 7752)$.*
- *Bước 1.* Ấn lần lượt: `5472` `÷` `7752` `=` → Màn hình hiện ra $\dfrac{12}{17}$.
- *Bước 2.* Tiếp tục ấn: `×` `17` `=` → Màn hình hiện ra $12$.
- *Bước 3.* Ấn tiếp: `x⁻¹` `×` `5472` `=` → Màn hình hiện số $456$.
- *Đáp số:* $\text{ƯCLN}(5472; 7752) = 456$.

*Nhận xét.* Ta có thể tìm ước chung lớn nhất của nhiều số dựa vào nhận xét: $\text{ƯCLN}(a; b; c) = \text{ƯCLN}(\text{ƯCLN}(a; b); c)$.

**Thí dụ 2.** *Tìm $\text{BCNN}(5670; 15498)$.*
- *Bước 1.* Ấn lần lượt: `5670` `÷` `15498` `=` (hiện $\frac{15}{41}$), `×` `41` `=`, `x⁻¹` `×` `5670` `=` → Màn hình hiện ra số $378$, nên $\text{ƯCLN}(5670; 15498) = 378$.
- *Bước 2.* Tiếp tục ấn: `x⁻¹` `×` `5670` `×` `15498` `=` → Màn hình hiện ra số $232470$.
- *Đáp số:* $\text{BCNN}(5670; 15498) = 232470$.

**Bài tập áp dụng.** Xác định $a, b, c, d$ biết rằng:
- $a = \text{ƯCLN}(97110; 13695)$;
- $b = \text{BCNN}(20622; 8683)$;
- $c = \text{ƯCLN}(8992; 31472)$;
- $d = \text{BCNN}(708; 26903)$.

## 2. Rút gọn biểu thức $\sqrt{a \pm \sqrt{b}}$

Trước hết ta chứng minh bài toán sau: *Nếu $m$ và $n$ là hai nghiệm dương của phương trình bậc hai*

$$x^2 - ax + \frac{b}{4} = 0 \qquad (1)$$

*thì* $\sqrt{a \pm \sqrt{b}} = \left|\sqrt{m} \pm \sqrt{n}\right|$.

*Chứng minh.* Do $m$ và $n$ là hai nghiệm dương của phương trình $(1)$ nên có $m + n = a$ và $mn = \dfrac{b}{4}$, suy ra $b = 4mn$. Từ đó

$$\sqrt{a \pm \sqrt{b}} = \sqrt{m + n \pm \sqrt{4mn}} = \sqrt{(\sqrt{m} \pm \sqrt{n})^2} = \left|\sqrt{m} \pm \sqrt{n}\right|. \qquad (2)$$

**Thí dụ 3.** *Tính $\sqrt{38 - 12\sqrt{10}}$.*
- Ấn `MODE / EQN`, chọn phương trình bậc hai $ax^2 + bx + c = 0$.
- Ấn `1` `=` để chọn hệ số $a = 1$; ấn `-38` `=` để chọn hệ số $b = -38$; ấn `12` `x²` `×` `10` `÷` `4` `=` để chọn hệ số $c$.
- Ấn `=` tìm được $x_1 = 20$; ấn `=` tìm được $x_2 = 18$.
- Vậy $m = 20$ và $n = 18$. Theo $(2)$ ta có

$$\sqrt{38 - 12\sqrt{10}} = |\sqrt{20} - \sqrt{18}| = 2\sqrt{5} - 3\sqrt{2}.$$

**Bài tập áp dụng.** Rút gọn các biểu thức sau:
- a) $A = \sqrt{70 - 20\sqrt{10}}$;
- b) $B = \sqrt{73 + 12\sqrt{35}}$;
- c) $C = \sqrt{294 - 24\sqrt{90}}$.
