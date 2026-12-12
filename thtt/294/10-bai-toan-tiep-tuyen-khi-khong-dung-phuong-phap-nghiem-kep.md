---
layout: thtt_article
title: "Bài toán tiếp tuyến khi không dùng phương pháp nghiệm kép"
slug: "10-bai-toan-tiep-tuyen-khi-khong-dung-phuong-phap-nghiem-kep"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Văn Quý (GV THPT Bến Tre, tỉnh Bến Tre)"
issue: 294
month: "12"
year: 2001
magazine_pages: "22–23"
pages: "22–23"
lang: vi
permalink: /thtt/294/10-bai-toan-tiep-tuyen-khi-khong-dung-phuong-phap-nghiem-kep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/294/photos/banner-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy và học toán">
</figure>

*LTS: Theo quy định của Bộ GD–ĐT kể từ năm học 2000–2001 không được dùng phương pháp nghiệm kép để giải quyết các bài toán về tiếp tuyến và sự tiếp xúc của 2 đồ thị. Để giải các bài toán dạng này ta cần dùng kết quả sau: Đồ thị của $(C): y = f(x)$ tiếp xúc với đồ thị của $y = g(x) \iff$ Hệ $\begin{cases} f(x) = g(x) \\ f'(x) = g'(x) \end{cases}$ có nghiệm. Thực tế cho thấy nhiều giáo viên và học sinh rất lúng túng khi giải các bài toán về tiếp tuyến trong chương trình thi đại học mà trước đây được giải bằng phương pháp nghiệm kép. Diễn đàn dạy học toán xin giới thiệu bài viết này nhằm tháo gỡ khó khăn hiện nay ở các trường phổ thông, rất mong các bạn trao đổi thêm.*

**Ví dụ 1.** Viết phương trình tiếp tuyến của đồ thị $(C)$ của hàm số $y = \dfrac{2x^2 - 3x + 2}{x - 1}$, biết tiếp tuyến đi qua $A(4; 1)$.

**Giải.** $y = 2x - 1 + \dfrac{1}{x - 1}$. Đường thẳng $(D)$ đi qua $A$ với hệ số góc $k$ có phương trình $y = k(x - 4) + 1$.
$(D)$ tiếp xúc $(C) \iff$ Hệ $(\text{I})$ sau có nghiệm:
$$(\text{I}) \begin{cases} 2x - 1 + \dfrac{1}{x - 1} = k(x - 1) + 1 - 3k \quad (1) \\ 2 - \dfrac{1}{(x - 1)^2} = k \quad (2). \end{cases}$$
Biến đổi hệ $(\text{I})$:
$$\begin{aligned}
(\text{I}) &\iff \begin{cases} 2x - 1 + \dfrac{1}{x - 1} = 2(x - 1) - \dfrac{1}{x - 1} + 1 - 3k \\ k = 2 - \dfrac{1}{(x - 1)^2} \end{cases} \\
&\iff \begin{cases} \dfrac{1}{x - 1} = -\dfrac{3k}{2} \\ k = 2 - \dfrac{9k^2}{4} \end{cases} \iff \begin{cases} \dfrac{1}{x - 1} = -\dfrac{3k}{2} \\ 9k^2 + 4k - 8 = 0 \end{cases} \iff \begin{cases} \dfrac{1}{x - 1} = -\dfrac{3k}{2} \\ k = \dfrac{-2 \pm \sqrt{76}}{9}. \end{cases}
\end{aligned}$$
Vậy tìm được $2$ tiếp tuyến $(D_1), (D_2)$ có phương trình:
$$y = \left(\frac{-2 \pm \sqrt{76}}{9}\right)(x - 4) + 1.$$

*Nhận xét.* Cần chú ý thủ thuật viết $y = k(x - 4) + 1$ về dạng $y = k(x - 1) + (1 - 3k)$. Khi thay $k = 2 - \dfrac{1}{(x - 1)^2}$ vào (1), ta chỉ thay vào $k(x - 1)$ và không thay vào $(1 - 3k)$.

**Ví dụ 2.** Tìm quỹ tích các điểm $M$ trong mặt phẳng sao cho từ $M$ có thể kẻ được $2$ tiếp tuyến với đồ thị $(C)$ của hàm số $y = \dfrac{x^2 + 3x + 3}{x + 1}$ và $2$ tiếp tuyến ấy vuông góc.

**Giải.** $y = x + 2 + \dfrac{1}{x + 1}$. Giả sử đường thẳng $(D)$ đi qua $M(a; b)$ có hệ số góc $k$, thì phương trình của $(D)$ có dạng $y = k(x - a) + b \iff y = k(x + 1) + b - (a + 1)k$.
$(D)$ tiếp xúc $(C) \iff$ Hệ $(\text{II})$ sau có nghiệm:
$$(\text{II}) \begin{cases} x + 2 + \dfrac{1}{x + 1} = k(x + 1) + b - (a + 1)k \\ k = 1 - \dfrac{1}{(x + 1)^2} \end{cases} \iff \begin{cases} \dfrac{1}{x + 1} = \dfrac{(b - 1) - (a + 1)k}{2} \\ k = 1 - \dfrac{[(b - 1) - (a + 1)k]^2}{4}. \end{cases}$$
Đặt $f(k) = (a + 1)^2 k^2 + 2[2 - (a + 1)(b - 1)]k + (b - 1)^2 - 4$.
Yêu cầu bài toán dẫn đến phương trình $f(k) = 0$ có $2$ nghiệm $k_1, k_2$ khác $\dfrac{b - 1}{a + 1}$ và $k_1 k_2 = -1$, nghĩa là:
$$\begin{cases} a \ne -1 \\ f\left(\dfrac{b - 1}{a + 1}\right) = \dfrac{4(b - 1)}{a + 1} - 4 \ne 0 \\ k_1 k_2 = \dfrac{(b - 1)^2 - 4}{(a + 1)^2} = -1 \end{cases} \iff \begin{cases} a \ne -1 \\ b \ne a + 2 \\ (a + 1)^2 + (b - 1)^2 = 4. \end{cases}$$
Vậy quỹ tích các điểm $M$ là đường tròn $(T)$ có tâm $I(-1; 1)$ ($I$ là tâm đối xứng của $(C)$) bán kính $R = 2$, bỏ đi $4$ điểm, đó là các giao điểm của $(T)$ với $2$ đường tiệm cận của $(C)$ là $x = -1,\; y = x + 2$.

*Nhận xét.* Nếu ta tịnh tiến theo $\overrightarrow{OI}$ với $I(-1; 1)$ thì phương trình của $(C)$ trong hệ tọa độ $IXY$ là $Y = X + \dfrac{1}{X}$ và giải theo phương pháp trên thì việc tính toán sẽ gọn hơn.

**Ví dụ 3.** Viết phương trình tiếp tuyến chung của $2$ đồ thị $(P_1)$ và $(P_2)$ sau:
$$(P_1): y = x^2 - 5x + 6 \quad \text{và} \quad (P_2): y = -x^2 - x - 14.$$

**Giải.** Xét đồ thị $(D)$ của $y = ax + b$ và đồ thị $(P)$ của $y = \alpha x^2 + \beta x + \gamma$ ($\alpha \ne 0$).
$(D)$ tiếp xúc $(P) \iff$ Hệ $(\text{III})$ sau có nghiệm:
$$(\text{III}) \begin{cases} \alpha x^2 + \beta x + \gamma = ax + b \\ 2\alpha x + \beta = a \end{cases} \iff \begin{cases} x = \dfrac{a - \beta}{2\alpha} \\ (\beta - a)^2 - 4\alpha(\gamma - b) = 0. \qquad (*) \end{cases}$$
Vậy $(*)$ là điều kiện để $(D)$ tiếp xúc $(P)$. Áp dụng kết quả $(*)$ có: Đường thẳng $(D)$ là tiếp tuyến chung của $(P_1)$ và $(P_2)$
$$\iff \begin{cases} (-5 - a)^2 - 4(6 - b) = 0 \\ (-1 - a)^2 + 4(-14 - b) = 0 \end{cases} \iff \begin{cases} a^2 + 10a + 4b + 1 = 0 \\ a^2 + 2a - 4b - 55 = 0 \end{cases} \iff \begin{cases} a^2 + 10a + 4b + 1 = 0 \\ a^2 + 6a - 27 = 0 \end{cases} \iff \left[\begin{aligned} &a = 3,\; b = -10 \\ &a = -9,\; b = 2. \end{aligned}\right.$$
Vậy có $2$ tiếp tuyến chung $(D_1)$ và $(D_2)$ với phương trình $y = 3x - 10$ và $y = -9x + 2$.

*Nhận xét.* Hệ thức $(*)$ chính là điều kiện để phương trình $\alpha x^2 + \beta x + \gamma = ax + b$ có nghiệm kép.

> **Đón đọc TOÁN HỌC TUỔI TRẺ số 295 (1-2002):**
> - Đặt ẩn phụ để chứng minh bất đẳng thức có điều kiện
> - Phương pháp đại số hóa để chứng minh bất đẳng thức trong tam giác
> - Những bài tập giải bằng phương pháp tích ngoài của hai vectơ
> - Đề thi Olympic toán của Anh năm 2001
> - Bài toán về phân số Ai Cập
>
> Và các bài vui vẻ hấp dẫn: Giải trí toán học, Toán học muôn màu, Sai lầm ở đâu, Câu lạc bộ toán... Các bạn nhớ đặt mua THTT cho năm 2002 nhé! — *THTT*
