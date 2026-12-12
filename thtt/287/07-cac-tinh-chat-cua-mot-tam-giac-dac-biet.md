---
layout: thtt_article
title: "Các tính chất của một tam giác đặc biệt"
slug: "07-cac-tinh-chat-cua-mot-tam-giac-dac-biet"
section: "Chuẩn bị thi vào đại học"
author: "Bùi Minh Duy (SV 33B, khoa Toán ĐHSP Thái Nguyên)"
issue: 287
month: "05"
year: 2001
magazine_pages: "8"
pages: "8"
lang: vi
permalink: /thtt/287/07-cac-tinh-chat-cua-mot-tam-giac-dac-biet/
---

Nhằm giúp các bạn đọc đang ôn thi đại học bớt lúng túng và có cách nhìn toàn vẹn hơn, chúng tôi xin giới thiệu một dạng tam giác đặc biệt với nhiều tính chất mà các tính chất này đã được nhiều trường sử dụng để ra đề thi đại học.

Đó là tam giác $ABC$, có $\hat{C} = 2\hat{B} = 4\hat{A}$.

**Tính chất 1.** $\dfrac{1}{BC} = \dfrac{1}{AB} + \dfrac{1}{AC}$.

*(Đề thi ĐH Hàng Hải – 1996. Đây cũng là đề $137.\text{III}_2$ – Bộ đề thi TS Đại học.)*

*Chứng minh.* Từ giả thiết suy ra $\hat{A} + \hat{B} + \hat{C} = \hat{A} + 2\hat{A} + 4\hat{A} = 7\hat{A}$.
Vậy $\hat{A} = \dfrac{\pi}{7} \Rightarrow \hat{B} = \dfrac{2\pi}{7}$, $\hat{C} = \dfrac{4\pi}{7}$.

Bây giờ áp dụng định lí hàm số sin và biến đổi vế trái biểu thức:
$$\begin{aligned}
\frac{1}{AB} + \frac{1}{AC} &= \frac{1}{2R\sin C} + \frac{1}{2R\sin B} = \frac{1}{2R}\left(\frac{\sin C + \sin B}{\sin B \cdot \sin C}\right) \\
&= \frac{1}{2R}\left(\frac{\sin\dfrac{4\pi}{7} + \sin\dfrac{2\pi}{7}}{\sin\dfrac{2\pi}{7} \cdot \sin\dfrac{4\pi}{7}}\right) = \frac{1}{2R} \cdot \frac{2\sin\dfrac{3\pi}{7} \cdot \cos\dfrac{\pi}{7}}{\sin\dfrac{2\pi}{7} \cdot \sin\dfrac{3\pi}{7}} = \frac{1}{2R\sin\dfrac{\pi}{7}} = \frac{1}{BC}.
\end{aligned}$$

**Tính chất 2.** $\cos A \cdot \cos B \cdot \cos C = -\dfrac{1}{8}$.

*(Đề thi Cao đẳng SP Thái Nguyên 1997.)*

Bài toán quy về tính giá trị của tích
$$M = \cos\frac{\pi}{7}\cos\frac{2\pi}{7}\cos\frac{4\pi}{7}.$$
Dễ dàng tính được trị số của tích này nếu nhân $8\sin\dfrac{\pi}{7}$ vào biểu thức trên.

Bây giờ ta sử dụng tính chất 2 để suy ra các tính chất sau:

**Tính chất 3.** $\cos^2 A + \cos^2 B + \cos^2 C = \dfrac{5}{4}$.

*(Đề $137, \text{III}_1$, Bộ đề thi TSĐH.)*

Sử dụng công thức hạ bậc và đẳng thức $\cos 2A + \cos 2B + \cos 2C = -1 - 4\cos A \cos B \cos C$. Ta có:
$$\cos^2 A + \cos^2 B + \cos^2 C = \frac{1 + \cos 2A + 1 + \cos 2B + 1 + \cos 2C}{2} = \frac{3 + (-1 - 4\cos A \cos B \cos C)}{2} = \frac{5}{4}.$$

Từ đó áp dụng định lí hàm số sin ta có:

**Tính chất 4.** $a^2 + b^2 + c^2 = 7R^2$, trong đó $R$ là bán kính đường tròn ngoại tiếp tam giác. *(Đề thi chọn đội tuyển học sinh giỏi 10, tỉnh Thái Bình.)*

Các bạn hãy tự chứng minh các tính chất sau:

**Tính chất 5.** $\cos A - \cos B - \cos C = \dfrac{1}{2}$. *(Đề thi ĐH Đà Nẵng 1998.)*

**Tính chất 6.** $\sin A - \sin B + \sin C = \dfrac{1}{2}$. *(Lưu ý: giá trị thực của $\sin\frac{\pi}{7} - \sin\frac{2\pi}{7} + \sin\frac{4\pi}{7}$ bằng $\frac{\sqrt{7}}{2}$; bài in giữ nguyên theo nguyên bản báo.)*

**Tính chất 7.** $\sin A + \sin B + \sin C = \dfrac{1}{2}\cot\dfrac{A}{2}$. *(Bản in gốc ghi $\cot\frac{A}{2}$ với $\frac{1}{2}$.)*

**Tính chất 8.** $h_a = h_b + h_c$ với $h_a, h_b, h_c$ là các đường cao tương ứng với các đỉnh $A, B, C$.

**Tính chất 9.** $bc = a(b + c)$.

**Tính chất 10.** $c^2 = a^2 + bc$.

Bây giờ ta xét một tính chất phức tạp và khó khăn hơn.

**Tính chất 11.** Gọi $O, H$ lần lượt là tâm đường tròn ngoại tiếp và trực tâm $\triangle ABC$ thì $OH = R\sqrt{2}$.

Bằng công cụ véctơ và hệ thức Leibnitz, ta có kết quả sau:
$$OH^2 = 9R^2 - (a^2 + b^2 + c^2).$$
(Bạn đọc có thể coi đây là đề tham khảo, tự tìm tòi và chứng minh lại.)

Đến đây lại áp dụng tính chất 4, ta được:
$$OH^2 = 9R^2 - 7R^2 = 2R^2 \Rightarrow OH = R\sqrt{2}.$$

Các bạn thấy đấy! Từ một đề toán và một vài tính chất đơn giản, ta có thể suy ra nhiều tính chất mới và các đề toán tương tự. Kì thi của các bạn đang tới gần. Chúc các bạn luôn tìm tòi được nhiều điều lí thú khi học tập và ôn thi.

Các bạn có thể tự luyện khả năng với các đề kiểu tương tự:

Với giả thiết của $\triangle ABC$ như trên, tính giá trị biểu thức:
a) $P = \tan A + \tan B + \tan C$;
b) $Q = \dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2}$.

Chúc các bạn thành công!
