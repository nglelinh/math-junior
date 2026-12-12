---
layout: thtt_article
title: "Sai lầm ở đâu? (Giải đáp số 500 & Bài mới)"
slug: sai-lam-o-dau
section: Sai lầm ở đâu?
author: KIHIVI & Trần Minh Hiền (GV THPT chuyên Quang Trung, Bình Phước)
issue: 504
month: "06"
year: 2019
magazine_pages: "47"
pages: [49]
lang: vi
permalink: /thtt/504/sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/504/photos/header-sai-lam.webp' | relative_url }}" alt="Tiêu đề mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Điểm cực trị của hàm số!

*(Đề đăng trên TH&TT số 500, tháng 2 năm 2019)*

**Phân tích và đáp án.** Cách giải 1 theo quy tắc 2 là đúng. Cách giải 2 sai bởi khẳng định: *"Hàm số $f(t)$ không có cực trị suy ra $f(x)$ không có cực trị"* là không đúng. Lời giải 2 sử dụng định lý cơ sở của quy tắc 1 nhưng học sinh này đang xét dấu đạo hàm của hàm số theo biến mới chứ không phải hàm ban đầu. Vì hàm ban đầu có $f'(x) = f'(t) \cdot t'(x)$ nên dấu của $f'(x)$ không chỉ phụ thuộc vào dấu của $f'(t)$ mà còn phụ thuộc vào dấu của $t'(x)$. Trong trường hợp này $t'(x) = 2\cos 2x$ không mang dấu cố định. Mở rộng, để khẳng định trên là đúng ta cần thêm điều kiện hàm $t'(x) > 0$. Khi đó dấu của $f'(x)$ là dấu của $f'(t)$.

*Nhận xét.* Một số bạn tham gia bài này nhưng phát hiện không đúng sai lầm.

*KIHIVI*

## Sai ở đâu!

Trong đề ôn tập chuẩn bị kỳ thi THPT quốc gia năm 2019, có một bài toán trắc nghiệm như sau:

*Trong mặt phẳng $Oxy$ cho đồ thị hai hàm số $y = (\sqrt{3})^x\; (C_1)$ và $y = \left(\dfrac{1}{\sqrt{3}}\right)^x\; (C_2)$. Gọi $A, B$ là hai điểm lần lượt nằm trên đồ thị $(C_1)$ và $(C_2)$, với $A$ có hoành độ lớn hơn $1$, sao cho tam giác $OAB$ đều. Tính diện tích tam giác $OAB$.*

A. $\sqrt{3}$ &nbsp;&nbsp; B. $3\sqrt{3}$ &nbsp;&nbsp; C. $6\sqrt{3}$ &nbsp;&nbsp; D. $9\sqrt{3}$.

Khi chấm điểm và kiểm tra các lỗi sai, ngạc nhiên là hầu hết các em đều làm sai ở câu này, với đáp án chọn là A. Để biết lỗi sai ở đâu, thầy giáo yêu cầu một học sinh khá (giải được câu này chứ không phải chọn ngẫu nhiên) lên bảng giải và cùng phân tích cho cả lớp.

**Lời giải của bạn đó như sau:**

Do hai đồ thị $(C_1)$ và $(C_2)$ đối xứng nhau qua trục tung, tam giác $OAB$ đều nên $OA = OB$, do đó hai điểm $A, B$ cũng đối xứng nhau qua trục tung.

Chú ý rằng $\left(\dfrac{1}{b}\right)^{-x} = b^x$, gọi hai điểm $A(a; (\sqrt{3})^a)$ và $B(-a; (\sqrt{3})^a)$. Khi đó $H(0; (\sqrt{3})^a)$ là trung điểm $AB$ và $AB = 2a$. Do tam giác $OAB$ đều nên
$$OH = \frac{\sqrt{3}}{2}AB \Rightarrow (\sqrt{3})^a = \frac{\sqrt{3}}{2} \cdot 2a \Rightarrow (\sqrt{3})^{a-1} = a \quad (1).$$
Nhận thấy ngay phương trình $(1)$ có nghiệm $a = 1$, và tính được $AB = 2$ nên diện tích tam giác $OAB$ là $\dfrac{\sqrt{3}}{4} \cdot 2^2 = \sqrt{3}$. Trong bốn đáp án có đáp án A trùng với kết quả. Vậy A là phương án cần chọn.

**Theo bạn thì lời giải trên sai ở đâu? Lời giải đúng là thế nào?**

*TRẦN MINH HIỀN (GV THPT chuyên Quang Trung, Bình Phước)*
