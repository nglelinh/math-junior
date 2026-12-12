---
layout: thtt_article
title: "Phân tích, bình luận một số câu vận dụng, vận dụng cao trong đề thi tốt nghiệp THPT năm 2021"
issue: 532
order: 4
section: "Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia"
authors: "Trương Quốc Toản và Ban quản trị Nhóm giáo viên Toán Việt Nam"
pages: "11–19"
permalink: /thtt/532/phan-tich-binh-luan-cau-van-dung-cao-de-thi-thpt-2021/
---

<figure class="thtt-fig thtt-banner">
  <img src="{{ '/public/thtt/532/photos/sec-thptqg.webp' | relative_url }}" alt="Chuẩn bị cho kỳ thi Trung học phổ thông Quốc gia" loading="lazy">
</figure>

Kỳ thi tốt nghiệp THPT năm 2021 diễn ra trong hai đợt. Bài thi môn Toán cả hai đợt năm nay nhìn chung về mức độ tương đương nhau; nội dung đề thi nằm trong chương trình cấp THPT, chủ yếu là chương trình lớp 12, đảm bảo kiến thức cơ bản để xét tốt nghiệp THPT và có độ phân hóa phù hợp để các cơ sở giáo dục đại học, giáo dục nghề nghiệp lấy kết quả thi để xét tuyển sinh.

Đề thi gồm 24 mã đề được sinh ra từ 4 mã đề gốc 101, 102, 103, 104. Các mã đề gốc có nội dung tương tự nhau, trong đó 38 câu đầu ở mức độ nhận biết, thông hiểu được ra trong các mã đề nhằm kiểm tra kiến thức cơ bản của lớp 11, lớp 12; trong các mã đề từ câu 39 đến câu 45 kiểm tra kiến thức học sinh ở mức độ vận dụng, từ câu 46 đến câu 50 ở mức độ vận dụng cao đã thể hiện rõ tính phân hóa bằng cách sử dụng tổng hợp các kiến thức trong chương trình THPT. Học sinh có học lực khá, giỏi; có kỹ năng phân tích, tổng hợp, tính toán, liên hệ tốt với các kiến thức nội bộ toán học thì mới có thể hoàn thành tốt bài thi.

Để có cái nhìn một cách toàn diện về đề thi môn Toán cả hai đợt năm 2021, bên cạnh việc chỉ ra những kiến thức cơ bản vận dụng, những kỹ năng cần thiết để trả lời nhanh câu hỏi trắc nghiệm và chỉ ra những sai lầm mà các em thường gặp khi giải toán, Ban quản trị **Nhóm giáo viên Toán Việt Nam** xin giới thiệu với quý thầy cô và các em học sinh bài viết: *"Phân tích, bình luận một số các câu vận dụng, vận dụng cao trong đề thi tốt nghiệp THPT năm 2021"*. Hy vọng, bài viết sẽ giúp quý thầy cô có cái nhìn toàn diện về bài thi môn Toán năm 2021, đồng thời giúp các em học sinh có tài liệu tham khảo ôn thi TNTHPT năm 2022 và rèn luyện tốt kỹ năng thi trắc nghiệm bài thi môn Toán.

## Câu 39 (Đề thi TNTHPT đợt 1 – mã 101)

*Cho hàm số $f(x) = \begin{cases} 2x + 5 & \text{khi } x \ge 1 \\ 3x^2 + 4 & \text{khi } x < 1 \end{cases}$. Giả sử $F$ là nguyên hàm của $f$ trên $\mathbb{R}$ thỏa mãn $F(0) = 2$. Giá trị của $F(-1) + 2F(2)$ bằng*

A. $27$. &emsp; B. $29$. &emsp; C. $12$. &emsp; D. $33$.

**Lời giải.** Ta có:
$$f(x) = \begin{cases} 2x + 5 & \text{khi } x \ge 1 \\ 3x^2 + 4 & \text{khi } x < 1 \end{cases} \Rightarrow F(x) = \begin{cases} x^2 + 5x + C_1 & \text{khi } x \ge 1 \\ x^3 + 4x + C_2 & \text{khi } x < 1. \end{cases}$$
Vì $F(0) = 2 \Rightarrow C_2 = 2$, nên
$$F(x) = \begin{cases} x^2 + 5x + C_1 & \text{khi } x \ge 1 \\ x^3 + 4x + 2 & \text{khi } x < 1. \end{cases}$$
Do hàm số $F$ có đạo hàm trên $\mathbb{R}$ nên $F$ liên tục trên $\mathbb{R}$, do đó hàm số $F$ liên tục tại $x = 1$. Suy ra:
$$\lim_{x \to 1^+} F(x) = \lim_{x \to 1^-} F(x) \Leftrightarrow \lim_{x \to 1^+} (x^2 + 5x + C_1) = \lim_{x \to 1^-} (x^3 + 4x + 2)$$
$$\Leftrightarrow 1 + 5 + C_1 = 1 + 4 + 2 \Leftrightarrow C_1 = 1 \Rightarrow F(x) = \begin{cases} x^2 + 5x + 1 & \text{khi } x \ge 1 \\ x^3 + 4x + 2 & \text{khi } x < 1. \end{cases}$$
Vậy $F(-1) + 2F(2) = -3 + 2\cdot 15 = 27 \Rightarrow$ **chọn A**.

**Nhận xét.**
- Đây là câu hỏi yêu cầu tính giá trị của biểu thức chứa các giá trị của nguyên hàm tại một điểm. Khó khăn mà học sinh gặp phải trong câu hỏi này là hàm số cho bởi nhiều công thức và xác định hằng số $C$ của nguyên hàm thỏa mãn yêu cầu giả thiết của bài toán. Để giải quyết câu hỏi này trước tiên học sinh phải có kỹ năng thành thạo tính nguyên hàm và mấu chốt để giải quyết câu hỏi này là tìm hằng số $C$ thỏa mãn giả thiết của câu hỏi thông qua tính chất liên tục của hàm số đã cho tại điểm $x = 1$.
- *Một số sai lầm học sinh thường gặp khi giải câu này là:* Thứ nhất, sau khi tìm được hàm số $F(x)$ học sinh thay cả hai giá trị $-1; 2$ vào công thức $F(x) = x^3 + 4x + 2$ hoặc thay hai giá trị $-1; 2$ vào hai công thức ngược lại sẽ dẫn đến chọn đáp án D. Thứ hai, khi tìm hàm số $F(x)$ không sử dụng tính chất liên tục của hàm số $F(x)$ tại điểm $x = 1$ nên tìm được $F(x) = \begin{cases} x^2 + 5x + 2 & \text{khi } x \ge 1 \\ x^3 + 4x + 2 & \text{khi } x < 1 \end{cases}$, sẽ dẫn đến chọn đáp án B.
- **Câu hỏi cùng mức độ (Câu 39 đề thi TNTHPT đợt 2 – mã 102).** *Cho hàm số $y = f(x)$ liên tục trên $[-1; 6]$ và có đồ thị là đường gấp khúc $ABC$ như hình dưới. Biết $F$ là nguyên hàm của $f$ thỏa mãn $F(-1) = -2$. Giá trị của $F(4) + F(6)$ bằng*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-04-c39-2.svg' | relative_url }}" alt="Đồ thị đường gấp khúc ABC (Câu 39 đợt 2)" loading="lazy">
</figure>

**A. $3$.** &emsp; B. $4$. &emsp; C. $8$. &emsp; D. $5$.

## Câu 40 (Đề thi TNTHPT đợt 1 – mã 101)

*Có bao nhiêu số nguyên $x$ thỏa mãn $(3^{x^2} - 9^x)\bigl[\log_3(x + 25) - 3\bigr] \le 0$?*

A. $27$. &emsp; B. Vô số. &emsp; C. $26$. &emsp; D. $25$.

**Lời giải.** Điều kiện xác định của BPT là $x > -25$. Đặt $A(x) = (3^{x^2} - 9^x)\bigl[\log_3(x + 25) - 3\bigr]$ với $x > -25$. BPT có dạng $A(x) \le 0$.

Ta có:
- $3^{x^2} - 9^x = 0 \Leftrightarrow x = 0$ hoặc $x = 2$.
- $\log_3(x + 25) - 3 = 0 \Leftrightarrow x = 2$.

Bảng xét dấu $A(x)$ như sau:

| $x$ | $-25$ | | $0$ | | $2$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $A(x)$ | $\Vert$ | $-$ | $0$ | $+$ | $0$ | $+$ | |

Từ đó, $A(x) \le 0 \Leftrightarrow \left[\begin{aligned} & x = 2 \\ & -25 < x \le 0 \end{aligned}\right. \Rightarrow x \in \{-24; -23; \ldots; 0; 2\}$ (do $x \in \mathbb{Z}$).

Vậy có $26$ nghiệm nguyên thỏa mãn $\Rightarrow$ **chọn C**.

**Nhận xét.**
- Đây là câu hỏi giải bất phương trình tích chứa biểu thức mũ và lôgarit. Để giải bất phương trình tích $f(x)\cdot g(x) \le 0$ thông thường ta lập bảng xét dấu $f(x)\cdot g(x)$. Từ bảng xét dấu suy ra tập nghiệm của bất phương trình. Trong quá trình xét dấu, học sinh cần lưu ý đến tính chất của hàm số mũ và hàm số lôgarit. Hoặc có thể tiếp cận cách giải khác chia các trường hợp của $f(x)$ sau khi đã nêu điều kiện xác định của BPT:
$$f(x)\cdot g(x) \le 0 \Leftrightarrow f(x) = 0 \text{ hoặc } \begin{cases} f(x) > 0 \\ g(x) \le 0 \end{cases} \text{ hoặc } \begin{cases} f(x) < 0 \\ g(x) \ge 0. \end{cases}$$
- *Một số sai lầm học sinh thường gặp khi giải câu này là:* Thứ nhất, không tìm điều kiện xác định của bất phương trình, sau khi giải sẽ chọn đáp án B. Thứ hai, dựa vào bảng xét dấu không lấy nghiệm của bất phương trình tại các điểm dấu bằng của bất phương trình xảy ra, dẫn đến chọn đáp án A hoặc D.
- **Câu hỏi cùng mức độ (Câu 40 đề thi TNTHPT đợt 2 – mã 102).** *Có bao nhiêu số nguyên $x$ thỏa mãn $\bigl[\log_3(x^2 + 1) - \log_3(x + 21)\bigr](16 - 2^{x-1}) \ge 0$?*

A. $17$. &emsp; **B. $18$.** &emsp; C. $16$. &emsp; D. Vô số.

## Câu 41 (Đề thi TNTHPT đợt 1 – mã 101)

*Cho hàm số bậc ba $y = f(x)$ có đồ thị là đường cong trong hình bên. Số nghiệm thực phân biệt của phương trình $f\bigl(f(x)\bigr) = 1$ là*

A. $9$. &emsp; B. $3$. &emsp; C. $6$. &emsp; D. $7$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-04-c41.svg' | relative_url }}" alt="Đồ thị hàm bậc ba y = f(x) và đường thẳng y = 1 (Câu 41)" loading="lazy">
</figure>

**Lời giải.** Từ đồ thị hàm số ta có:
$$f\bigl(f(x)\bigr) = 1 \Leftrightarrow \left[\begin{aligned} & f(x) = x_1 \quad (x_1 < -1) && (1) \\ & f(x) = 0 && (2) \\ & f(x) = x_2 \quad (1 < x_2 < 2) && (3). \end{aligned}\right.$$
Dựa vào đồ thị hàm số $y = f(x)$ suy ra: PT (1) có đúng $1$ nghiệm, PT (2) và (3) mỗi PT có $3$ nghiệm phân biệt và khác các nghiệm của các PT còn lại. Do đó PT ban đầu có $7$ nghiệm phân biệt nhau $\Rightarrow$ **chọn D**.

**Nhận xét.**
- Đây là câu hỏi quy về xét sự tương giao giữa đồ thị của hàm hợp của hàm số bậc 3 chưa xác định (hàm hợp của hàm ẩn) $y = f\bigl(f(x)\bigr)$ và đường thẳng $y = k$, trong đó $k$ là hằng số cho trước và đồ thị của hàm số $y = f(x)$ cũng cho trước. Để giải câu hỏi này học sinh phải nắm vững bài toán tương giao; có kỹ năng quan sát để xác định hoành độ giao điểm đồ thị hàm số $y = f(x)$ và đường thẳng $y = k$.
- *Một số sai lầm thường gặp khi học sinh giải câu này là:* Thứ nhất, quy việc tìm số nghiệm của PT $f\bigl(f(x)\bigr) = 1$ tương đương với số nghiệm của PT $f(x) = 0$, dẫn đến chọn đáp án B. Thứ hai, thiếu kỹ năng lập luận nên ngộ nhận mỗi PT (1), (2), (3) đều có 3 nghiệm phân biệt dẫn đến chọn đáp án A.
- **Câu hỏi cùng mức độ (Câu 41 đề thi TNTHPT đợt 2 – mã 102).** *Cho hàm số $f(x) = ax^4 + bx^3 + cx^2$ ($a, b, c \in \mathbb{R}$). Hàm số $y = f'(x)$ có đồ thị như hình bên. Số nghiệm thực phân biệt của phương trình $3f(x) - 4 = 0$ là*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-04-c41-2.svg' | relative_url }}" alt="Đồ thị hàm số y = f'(x) (Câu 41 đợt 2)" loading="lazy">
</figure>

A. $1$. &emsp; **B. $2$.** &emsp; C. $3$. &emsp; D. $4$.

## Câu 42 (Đề thi TNTHPT đợt 1 – mã 101)

*Cắt hình nón $(N)$ bởi mặt phẳng đi qua đỉnh và tạo với mặt phẳng chứa đáy một góc bằng $60^\circ$ ta thu được thiết diện là một tam giác đều cạnh $4a$. Diện tích xung quanh của $(N)$ bằng:*

A. $8\sqrt{7}\pi a^2$. &emsp; B. $4\sqrt{13}\pi a^2$. &emsp; C. $8\sqrt{13}\pi a^2$. &emsp; D. $4\sqrt{7}\pi a^2$.

**Lời giải.** Gọi $I$ là tâm đáy nón. Ta có thiết diện qua đỉnh là tam giác $SBA$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-04-c42.svg' | relative_url }}" alt="Thiết diện qua đỉnh của hình nón (Câu 42)" loading="lazy">
</figure>

Gọi $M$ là trung điểm của đoạn thẳng $AB \Rightarrow \widehat{SMI} = 60^\circ$. Do tam giác $SAB$ đều cạnh $4a \Rightarrow SM = \frac{4a\sqrt{3}}{2} = 2a\sqrt{3}$.

Xét tam giác $SIM$ vuông tại $I$ ta có $SI = 3a;\ IM = a\sqrt{3}$. Xét $\triangle IMA$ vuông tại $M$ ta có
$$IA = \sqrt{IM^2 + MA^2} = \sqrt{3a^2 + (2a)^2} = a\sqrt{7}.$$
Khi đó $S_{xq} = \pi r l = \pi \cdot a\sqrt{7} \cdot 4a = 4\sqrt{7}\pi a^2 \Rightarrow$ **chọn D**.

**Nhận xét.**
- Đây là câu hỏi quen thuộc tính diện tích xung quanh của hình nón. Để tính diện tích xung quanh của hình nón ta áp dụng công thức $S_{xq} = \pi r l$. Trong bài toán này đường sinh $l = 4a$, nên chúng ta chỉ cần xác định bán kính $r$ của hình nón $(N)$ thông qua giả thiết bài toán. Để làm được câu hỏi này ngoài việc nhớ công thức tính diện tích xung quanh của hình nón còn yêu cầu học sinh thành thạo cách xác định thiết diện của mặt phẳng đi qua đỉnh của hình nón với hình nón và xác định được góc giữa hai mặt phẳng.
- **Câu hỏi cùng mức độ (Câu 42 đề thi TNTHPT đợt 2 – mã 102).** *Cắt hình trụ $(T)$ bởi mặt phẳng song song với trục và cách trục một khoảng bằng $3a$, ta được thiết diện là một hình vuông có diện tích bằng $16a^2$. Diện tích xung quanh của $(T)$ bằng*

A. $\frac{16\sqrt{13}}{3}\pi a^2$. &emsp; B. $4\sqrt{12}\pi a^2$. &emsp; C. $\frac{8\sqrt{13}}{3}\pi a^2$. &emsp; **D. $8\sqrt{13}\pi a^2$.**

## Câu 43 (Đề thi TNTHPT đợt 1 – mã 101)

*Trên tập hợp các số phức, xét phương trình $z^2 - 2(m + 1)z + m^2 = 0$ ($m$ là tham số thực). Có bao nhiêu giá trị của $m$ để phương trình đó có nghiệm $z_0$ thỏa mãn $\lvert z_0 \rvert = 7$?*

A. $2$. &emsp; B. $3$. &emsp; C. $1$. &emsp; D. $4$.

**Lời giải.** Ta có $\Delta' = (m + 1)^2 - m^2 = 2m + 1$.

- **TH1:** $\Delta' \ge 0 \Leftrightarrow 2m + 1 \ge 0 \Leftrightarrow m \ge -\frac{1}{2}$, khi đó PT có nghiệm thực $z_0$ thỏa mãn $\lvert z_0 \rvert = 7 \Rightarrow z_0 = \pm 7$.
  Thay $z_0 = 7$ vào PT đã cho ta được $m^2 - 14m + 35 = 0 \Leftrightarrow m = 7 \pm \sqrt{14}$ (thỏa mãn $m \ge -\frac{1}{2}$). Thay $z_0 = -7$ vào PT đã cho ta được $m^2 + 14m + 63 = 0$ (vô nghiệm). Trường hợp này có $2$ giá trị $m$ thỏa mãn.

- **TH2:** PT không có nghiệm thực, có nghiệm phức $\Leftrightarrow \Delta' = 2m + 1 < 0 \Leftrightarrow m < -\frac{1}{2}$. Chú ý rằng nếu PT có nghiệm $z_0$ thì $\overline{z_0}$ cũng là nghiệm của PT, do đó theo định lí Viète ta có:
$$m^2 = z_0 \cdot \overline{z_0} = \lvert z_0 \rvert^2 = 7^2 \Leftrightarrow m = \pm 7.$$
  Đối chiếu điều kiện $m < -\frac{1}{2}$, trường hợp này ta được $m = -7$.

Vậy có $3$ giá trị $m$ thỏa mãn $\Rightarrow$ **chọn B**.

**Nhận xét.**
- Đây là câu hỏi quen thuộc tìm các giá trị của tham số $m$ để PT bậc hai với hệ số thực có nghiệm phức thỏa mãn điều kiện cho trước. Để giải quyết câu hỏi này trước tiên học sinh cần tính biệt thức $\Delta$; xét hai trường hợp $\Delta \ge 0, \Delta < 0$, đồng thời lưu ý khai thác điều kiện $\lvert z_0 \rvert = 7$ và nếu $z_0$ là một nghiệm phức của PT đã cho thì $\overline{z_0}$ cũng là nghiệm của nó để giải quyết trường hợp $\Delta < 0$.
- *Một số sai lầm thường gặp khi học sinh giải câu này là:* Thứ nhất, chỉ xét trường hợp PT có nghiệm thực thỏa mãn điều kiện, từ đó chọn đáp án A. Thứ hai, không xét trường hợp PT có nghiệm thực thỏa mãn điều kiện, từ đó chọn đáp án C. Thứ ba, xét các trường hợp của $\Delta$ nhưng không kiểm tra lại các giá trị của tham số tìm được, từ đó chọn đáp án D.
- **Câu hỏi cùng mức độ (Câu 48 đề thi TNTHPT đợt 2 – mã 102).** *Trên tập hợp các số phức, xét phương trình $z^2 + 4az + b^2 + 2 = 0$ ($a, b$ là các tham số thực). Có bao nhiêu cặp số thực $(a; b)$ sao cho phương trình đó có hai nghiệm $z_1, z_2$ thỏa mãn $z_1 + 2iz_2 = 3 + 3i$?*

A. $4$. &emsp; B. $1$. &emsp; C. $2$. &emsp; **D. $3$.**

## Câu 44 (Đề thi TNTHPT đợt 1 – mã 101)

*Xét các số phức $z, w$ thỏa mãn $\lvert z \rvert = 1$ và $\lvert w \rvert = 2$. Khi $\lvert z + i\overline{w} - 6 - 8i \rvert$ đạt giá trị nhỏ nhất, $\lvert z - w \rvert$ bằng*

A. $\frac{\sqrt{221}}{5}$. &emsp; B. $\sqrt{5}$. &emsp; C. $3$. &emsp; D. $\frac{\sqrt{29}}{5}$.

**Lời giải.** Gọi $M, N$ lần lượt là các điểm biểu diễn số phức $z - 6 - 8i$ và $-i\overline{w}$. Ta có:
$$\lvert z \rvert = 1 \Leftrightarrow \lvert (z - 6 - 8i) + (6 + 8i) \rvert = 1 \Leftrightarrow MI_1 = 1,$$
với $I_1(-6; -8)$. Suy ra tập hợp điểm $M$ là đường tròn $(C_1)$ tâm $I_1(-6; -8)$ và bán kính $R_1 = 1$.

Ta có $\lvert -i\overline{w} \rvert = \lvert -i \rvert \cdot \lvert \overline{w} \rvert = 2$ nên tập hợp điểm $N$ là đường tròn $(C_2)$ tâm $I_2(0; 0)$ và bán kính $R_2 = 2$. Tính được $I_1I_2 = 10$. Ta có:
$$\lvert z + i\overline{w} - 6 - 8i \rvert = MN \Rightarrow \min P = I_1I_2 - R_1 - R_2 = 10 - 1 - 2 = 7.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-04-c44.svg' | relative_url }}" alt="Hai đường tròn (C1) và (C2) (Câu 44)" loading="lazy">
</figure>

Đẳng thức xảy ra khi $M \equiv M_1;\ N \equiv N_1$ (hình vẽ), khi đó
$$
\begin{cases}
\overrightarrow{I_2M} = \dfrac{9}{10}\overrightarrow{I_2I_1} \\[6pt]
\overrightarrow{I_2N} = \dfrac{1}{5}\overrightarrow{I_2I_1}
\end{cases}
\Rightarrow
\begin{cases}
M\!\left(-\dfrac{27}{5}; -\dfrac{36}{5}\right) \\[6pt]
N\!\left(-\dfrac{6}{5}; -\dfrac{8}{5}\right)
\end{cases}
\Leftrightarrow
\begin{cases}
z - 6 - 8i = -\dfrac{27}{5} - \dfrac{36}{5}i \\[6pt]
-i\overline{w} = -\dfrac{6}{5} - \dfrac{8}{5}i
\end{cases}
\Leftrightarrow
\begin{cases}
z = \dfrac{3}{5} + \dfrac{4}{5}i \\[6pt]
w = \dfrac{8}{5} + \dfrac{6}{5}i
\end{cases}
$$
$$\Rightarrow \lvert z - w \rvert = \left\lvert -1 - \frac{2}{5}i \right\rvert = \frac{\sqrt{29}}{5} \Rightarrow \text{\textbf{chọn D.}}$$

**Nhận xét.**
- Đây là câu hỏi tìm môđun của số phức hay, có nhiều cách giải khác nhau, tùy khả năng và thói quen, người giải có thể lựa chọn phương pháp khác nhau để giải bài toán. Để giải quyết câu hỏi này yêu cầu học sinh phải nắm vững ý nghĩa hình học, môđun của số phức, các tính chất hình học. Mấu chốt trong lời giải trên là sử dụng tính chất: Nếu $M_1, M_2$ lần lượt biểu diễn cho các số phức $z_1, z_2$ thì $\lvert z_1 - z_2 \rvert = M_1M_2$ và khéo léo trong việc biểu diễn $\lvert z + i\overline{w} - 6 - 8i \rvert = MN$ thông qua giả thiết $\lvert z \rvert = 1, \lvert w \rvert = 2$. Khó khăn mà học sinh gặp phải khi đi giải câu này là không thiết lập được mối liên hệ giữa giả thiết và kết luận của câu hỏi để chuyển yêu cầu của câu hỏi đã cho về bài toán thường gặp. Ngoài cách tiếp cận lời giải câu hỏi trên, có thể sử dụng bất đẳng thức đại số để giải câu hỏi này.
- **Câu hỏi cùng mức độ (Câu 43 đề thi TNTHPT đợt 2 – mã 102).** *Xét các số phức $z, w$ thay đổi thỏa mãn $\lvert z \rvert = \lvert w \rvert = 4$ và $\lvert z - w \rvert = 4\sqrt{2}$. Giá trị nhỏ nhất của $\lvert z + 1 + i \rvert + \lvert w - 3 + 4i \rvert$ (bản in thiếu biểu thức) bằng*

A. $\sqrt{41}$. &emsp; B. $5 - 2\sqrt{2}$. &emsp; C. $5 - \sqrt{2}$. &emsp; **D. $\sqrt{13}$.**

## Câu 45 (Đề thi TNTHPT đợt 1 – mã 101)

*Trong không gian $Oxyz$, cho đường thẳng $d : \frac{x}{1} = \frac{y-1}{1} = \frac{z-2}{-1}$ và mặt phẳng $(P) : x + 2y + z - 4 = 0$. Hình chiếu vuông góc của $d$ trên $(P)$ là đường thẳng có phương trình*

A. $\frac{x}{2} = \frac{y+1}{1} = \frac{z+2}{-4}$. &emsp; B. $\frac{x}{3} = \frac{y+1}{-2} = \frac{z+2}{1}$. &emsp; C. $\frac{x}{2} = \frac{y-1}{1} = \frac{z-2}{-4}$. &emsp; D. $\frac{x}{3} = \frac{y-1}{-2} = \frac{z-2}{1}$.

**Lời giải.** Tọa độ giao điểm $A$ của $d$ và $(P)$ là nghiệm của hệ phương trình:
$$\begin{cases} \dfrac{x}{1} = \dfrac{y-1}{1} = \dfrac{z-2}{-1} \\ x + 2y + z - 4 = 0 \end{cases} \Leftrightarrow \begin{cases} x = 0 \\ y = 1 \\ z = 2 \end{cases} \Rightarrow A(0; 1; 2).$$
$(P)$ có một vectơ pháp tuyến $\vec{n}_P = (1; 2; 1)$, $d$ có một vectơ chỉ phương $\vec{u}_d = (1; 1; -1)$. Gọi $(Q)$ là mặt phẳng chứa $d$ và vuông góc với $(P)$. Khi đó hình chiếu vuông góc $d'$ của $d$ trên $(P)$ là giao tuyến của $(P)$ và $(Q)$. Mặt phẳng $(Q)$ có một vectơ pháp tuyến $\vec{n}_Q = [\vec{u}_d, \vec{n}_P] = (3; -2; 1)$. Do đó $d'$ có một vectơ chỉ phương là $\vec{u} = [\vec{n}_P, \vec{n}_Q] = (4; 2; -8)$.

Suy ra: $d' : \frac{x}{2} = \frac{y-1}{1} = \frac{z-2}{-4} \Rightarrow$ **chọn C**.

**Nhận xét.**
- Đây là câu hỏi quen thuộc về lập phương trình đường thẳng. Để lập phương trình đường thẳng thông thường chúng ta cần xác định hai yếu tố: một điểm thuộc đường thẳng và một vectơ chỉ phương. Trong bài toán này, hai yếu tố trên được xác định thông qua các bước sau:
  + Tìm tọa độ giao điểm $A$ của $d$ và $(P)$;
  + Dựng mặt phẳng $(Q)$ chứa $d$ và vuông góc với $(P)$;
  + Hình chiếu vuông góc $d'$ của $d$ trên $(P)$ là giao tuyến của $(P)$ và $(Q)$ nên $d'$ có một vectơ chỉ phương $\vec{u} = [\vec{n}_P, \vec{n}_Q]$ ($\vec{u} = [\vec{n}_P, [\vec{u}_d, \vec{n}_P]]$).
- Ngoài cách giải trên, có thể tiếp cận lời giải bằng cách: Tìm tọa độ giao điểm $A$ của $d$ và $(P)$; Chọn một điểm $M$ trên $d$ ($M \ne A$); Tìm hình chiếu của $M$ lên mặt phẳng $(P)$ là $H$; PT đường thẳng cần tìm đi qua hai điểm $A$ và $H$.
- **Câu hỏi cùng mức độ (Câu 46 đề thi TNTHPT đợt 2 – mã 102).** *Trong không gian $Oxyz$, cho điểm $A(3; 1; 1)$ và đường thẳng $d : \frac{x-1}{1} = \frac{y}{2} = \frac{z+1}{1}$. Đường thẳng đi qua $A$, cắt trục $Oy$ và vuông góc với $d$ có phương trình là*

A. $\begin{cases} x = 3 + t \\ y = 1 - t \\ z = 1 + t \end{cases}$ &emsp; B. $\begin{cases} x = -1 + t \\ y = 4 - 2t \\ z = -3 + 3t \end{cases}$ &emsp; C. $\begin{cases} x = 3 + 3t \\ y = 1 - t \\ z = 1 + t \end{cases}$ &emsp; **D.** $\begin{cases} x = -3 + 3t \\ y = 5 - 2t \\ z = -1 + t. \end{cases}$

## Câu 46 (Đề thi TNTHPT đợt 1 – mã 101)

*Cho hàm số $f(x) = x^3 + ax^2 + bx + c$ với $a, b, c$ là các số thực. Biết hàm số $g(x) = f(x) + f'(x) + f''(x)$ có hai giá trị cực trị là $-3$ và $6$. Diện tích hình phẳng giới hạn bởi các đường $y = \frac{f(x)}{g(x) + 6}$ và $y = 1$ bằng*

A. $2\ln 3$. &emsp; B. $\ln 3$. &emsp; C. $\ln 18$. &emsp; D. $2\ln 2$.

**Lời giải.** Ta có: $f'(x) = 3x^2 + 2ax + b;\ f''(x) = 6x + 2a;\ f'''(x) = 6$;
$$g(x) = f(x) + f'(x) + f''(x) \Rightarrow g'(x) = f'(x) + f''(x) + 6.$$
Vì $g(x)$ có hai giá trị cực trị là $-3$ và $6$ nên không giảm tổng quát, $g(x)$ có hai điểm cực trị là $x_1, x_2$ và $g(x_1) = -3,\ g(x_2) = 6$.

PT hoành độ giao điểm của hai đường $y = \frac{f(x)}{g(x) + 6}$ và $y = 1$ là:
$$\frac{f(x)}{g(x) + 6} = 1 \Leftrightarrow f(x) = g(x) + 6 \Leftrightarrow f(x) = f(x) + f'(x) + f''(x) + 6$$
$$\Leftrightarrow f'(x) + f''(x) + 6 = 0 \Leftrightarrow g'(x) = 0 \Leftrightarrow \left[\begin{aligned} & x = x_1 \\ & x = x_2. \end{aligned}\right.$$
Diện tích hình phẳng giới hạn bởi các đường $y = \frac{f(x)}{g(x) + 6}$ và $y = 1$ là:
$$
\begin{aligned}
S &= \left\lvert \int_{x_1}^{x_2} \left(\frac{f(x)}{g(x) + 6} - 1\right)\mathrm{d}x \right\rvert = \left\lvert \int_{x_1}^{x_2} \left(\frac{f(x) - g(x) - 6}{g(x) + 6}\right)\mathrm{d}x \right\rvert \\
&= \left\lvert \int_{x_1}^{x_2} \left(\frac{-f'(x) - f''(x) - 6}{g(x) + 6}\right)\mathrm{d}x \right\rvert = \left\lvert \int_{x_1}^{x_2} \left(\frac{-g'(x)}{g(x) + 6}\right)\mathrm{d}x \right\rvert \\
&= \left\lvert \int_{x_1}^{x_2} \frac{g'(x)}{g(x) + 6}\,\mathrm{d}x \right\rvert = \left\lvert \ln\lvert g(x) + 6 \rvert \Big|_{x_1}^{x_2} \right\rvert = \lvert \ln 12 - \ln 3 \rvert = 2\ln 2 \Rightarrow \text{\textbf{chọn D.}}
\end{aligned}
$$

**Nhận xét.**
- Đây là câu hỏi khá lạ với học sinh về tính diện tích hình phẳng giới hạn bởi một đường cho bởi hàm số chưa xác định công thức (hay còn gọi là hàm ẩn) và đường $y = 1$. Học sinh khá lúng túng khi giải quyết câu này, bởi thông thường học sinh sẽ xác định hàm ẩn thông qua giả thiết. Từ đó, đưa về bài toán quen thuộc. Để giải quyết bài toán này học sinh phải nhớ công thức tính diện tích của hình phẳng giới hạn bởi hai đường; thiết lập phương trình hoành độ giao điểm, biến đổi và thiết lập liên hệ nó với biểu thức $g'(x)$ để tìm cận; biến đổi công thức tính diện tích hình phẳng về bài toán tính tích phân quen thuộc.
- **Câu hỏi cùng mức độ (Câu 44 đề thi TNTHPT đợt 2 – mã 102).** *Cho hai hàm số $f(x) = ax^4 + bx^3 + cx^2 + 3x$ và $g(x) = mx^3 + nx^2 - x$, với $a, b, c, m, n \in \mathbb{R}$. Biết hàm số $y = f(x) - g(x)$ có ba điểm cực trị là $-1, 2$ và $3$. Diện tích hình phẳng giới hạn bởi hai đường $y = f'(x)$ và $y = g'(x)$ bằng*

A. $\frac{32}{3}$. &emsp; **B. $\frac{71}{9}$.** &emsp; C. $\frac{71}{6}$. &emsp; D. $\frac{64}{9}$.

## Câu 47 (Đề thi TNTHPT đợt 1 – mã 101)

*Có bao nhiêu số nguyên $y$ sao cho tồn tại $x \in \left(\frac{1}{3}; 3\right)$ thỏa mãn $27^{3x^2 + xy} = (1 + xy)27^{9x}$?*

A. $27$. &emsp; B. $9$. &emsp; C. $11$. &emsp; D. $12$.

**Lời giải.** Giả sử tồn tại $y \in \mathbb{Z}$ để PT trên có nghiệm $x \in \left(\frac{1}{3}; 3\right)$. Suy ra $1 + xy > 0$. Lấy lôgarit cơ số $27$ hai vế, PT đã cho tương đương với $3x^2 + (y - 9)x - \log_{27}(1 + xy) = 0$.

Xét hàm số $f(x) = 3x^2 + (y - 9)x - \log_{27}(1 + xy)$ với $x \in \left[\frac{1}{3}; 3\right]$.

- Với $y < 0$, do $\begin{cases} 1 + xy > 0 \\ x > \frac{1}{3} \end{cases} \Rightarrow y > -\frac{1}{x}$, suy ra $-3 < y < 0$ hay $y \in \{-1; -2\}$.
  - Với $y = -1$, ta có: $f(x) = 3x^2 - 10x - \log_{27}(1 - x)$ là hàm số liên tục trên $\left[\frac{2}{3}; 1\right)$. Do $f\!\left(\frac{2}{3}\right) = -5$ và $\lim_{x \to 1^-} f(x) = +\infty$ suy ra PT có nghiệm trên $\left(\frac{2}{3}; 1\right)$.
  - Với $y = -2$, ta có $f(x) = 3x^2 - 11x - \log_{27}(1 - 2x)$ là hàm số liên tục trên $\left[\frac{1}{3}; \frac{1}{2}\right)$. Do $f\!\left(\frac{1}{3}\right) = -3$ và $\lim_{x \to \left(\frac{1}{2}\right)^-} f(x) = +\infty$ suy ra PT có nghiệm trên $\left(\frac{1}{3}; \frac{1}{2}\right)$.
- Với $y = 0$, PT trở thành $3x^2 - 9x = 0 \Leftrightarrow \left[\begin{aligned} & x = 0 \\ & x = 3 \end{aligned}\right.$ không thỏa mãn.
- Với $y \ge 10$, ta có:
$$f'(x) = 6x + (y - 9) - \frac{y}{3(1 + xy)\ln 3},\qquad f''(x) = 6 + \frac{y^2}{3(1 + xy)^2\ln 3} > 0,\ \forall x \in \left(\frac{1}{3}; 3\right).$$
  Suy ra $f'(x)$ đồng biến trên $\left[\frac{1}{3}; 3\right]$. Do đó
$$f'(x) > f'\!\left(\frac{1}{3}\right) = 2 + (y - 9) - \frac{y}{(3 + y)\ln 3} > 0 \quad \left(\text{vì } (3 + y)\ln 3 > y \Rightarrow -\frac{y}{(3 + y)\ln 3} > -1\right).$$
  Suy ra $f(x)$ là đồng biến trên $\left[\frac{1}{3}; 3\right]$. Suy ra
$$f(x) > f\!\left(\frac{1}{3}\right) = \frac{y}{3} - \log_{27}\!\left(1 + \frac{y}{3}\right) - \frac{8}{3}.$$
  Xét hàm số $g(t) = t - \log_{27}(1 + t),\ t > 0$. Dễ thấy $g'(t) = 1 - \frac{1}{3(1 + t)\ln 3} > 0,\ \forall t > 0$, suy ra $g(t)$ là hàm đồng biến, do đó
$$f\!\left(\frac{1}{3}\right) = g\!\left(\frac{y}{3}\right) - \frac{8}{3} \ge g\!\left(\frac{10}{3}\right) - \frac{8}{3} > 0.$$
  Suy ra $f(x) > 0,\ \forall x \in \left(\frac{1}{3}; 3\right)$. Do đó PT trên không có nghiệm thuộc $\left(\frac{1}{3}; 3\right)$.
- Với $1 \le y \le 9$: Hàm số $f(x) = 3x^2 + (y - 9)x - \log_{27}(1 + xy)$ liên tục trên $\left[\frac{1}{3}; 3\right]$. Ta lại có hàm số $g(t) = t - \log_{27}(1 + t)$ đồng biến trên $(0; +\infty)$. Mà
$$f\!\left(\frac{1}{3}\right) = \frac{y}{3} - \log_{27}\!\left(1 + \frac{y}{3}\right) - \frac{8}{3} \Rightarrow f\!\left(\frac{1}{3}\right) = g\!\left(\frac{y}{3}\right) - \frac{8}{3} \le g(3) - \frac{8}{3} < 0,\ \forall y \in [1; 9].$$
  Mặt khác $f(3) = 3y - \log_{27}(1 + 3y) = g(3y) \ge g(3) > 0,\ \forall y \in [1; 9]$. Suy ra $f\!\left(\frac{1}{3}\right)\cdot f(3) < 0$. Do đó PT trên có nghiệm trên $\left(\frac{1}{3}; 3\right)$.

Vậy có tất cả $11$ giá trị nguyên của $y$ thỏa mãn yêu cầu $\Rightarrow$ **chọn C**.

**Nhận xét.**
- Đây là câu hỏi liên quan đến phương trình mũ chứa hai biến, có thể là câu khó nhất của đề thi. Để giải quyết được câu hỏi này yêu cầu học sinh phải có vốn kiến thức tổng hợp như: Dựa vào giả thiết đã cho tìm điều kiện cho các biến; Coi $y$ như tham số, lấy lôgarit cơ số $27$ hai vế, sau đó đưa phương trình về dạng $f(x) = 0$; sử dụng phương pháp hàm số để xét hàm số $f(x)$ trên mỗi miền con của tham số $y$; đồng thời sử dụng các kết quả quen thuộc như:
  + Nếu $f$ liên tục trên đoạn $[a; b]$ và $f(a)\cdot f(b) < 0$ thì phương trình $f(x) = 0$ có ít nhất một nghiệm trên khoảng $(a; b)$.
  + Nếu $a \ge e$ thì hàm số $f(x) = \log_a(1 + x) - x$ nghịch biến trên $(0; +\infty)$.
- **Câu hỏi cùng mức độ (Câu 45 đề thi TNTHPT đợt 2 – mã 102).** *Có bao nhiêu số nguyên dương $y$ sao cho tồn tại số thực $x \in (1; 5)$ thỏa mãn $4(x - 1)e^x = y(e^x + xy - 2x^2 - 3)$?*

A. $14$. &emsp; **B. $12$.** &emsp; C. $10$. &emsp; D. $11$.

## Câu 48 (Đề thi TNTHPT đợt 1 – mã 101)

*Cho khối hộp chữ nhật $ABCD.A'B'C'D'$ có đáy là hình vuông, $BD = 2a$, góc giữa hai mặt phẳng $(A'BD)$ và $(ABCD)$ bằng $30^\circ$. Thể tích của khối hộp chữ nhật đã cho bằng*

A. $6\sqrt{3}a^3$. &emsp; B. $\frac{2\sqrt{3}}{9}a^3$. &emsp; C. $2\sqrt{3}a^3$. &emsp; D. $\frac{2\sqrt{3}}{3}a^3$.

**Lời giải.** Gọi $O$ là tâm hình vuông $ABCD$. Vì $BD \perp OA$ và $BD \perp AA'$ nên $BD \perp (A'OA) \Rightarrow BD \perp OA'$. Lại có: $(A'BD) \cap (ABCD) = BD$. Do đó $\widehat{A'OA} = 30^\circ$ (hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-04-c48.svg' | relative_url }}" alt="Khối hộp chữ nhật ABCD.A'B'C'D' (Câu 48)" loading="lazy">
</figure>

Vì tứ giác $ABCD$ là hình vuông có $BD = 2a$ nên $OA = a$ và $AB = AD = a\sqrt{2}$. Xét tam giác $A'AO$ vuông tại $A$ có $OA = a$ và $\widehat{A'OA} = 30^\circ$ nên $AA' = OA\cdot \tan 30^\circ = \frac{a\sqrt{3}}{3}$.

Vậy thể tích khối hộp chữ nhật $V = AB \cdot AD \cdot AA' = a\sqrt{2}\cdot a\sqrt{2}\cdot \frac{a\sqrt{3}}{3} = \frac{2\sqrt{3}}{3}a^3 \Rightarrow$ **chọn D**.

**Nhận xét.**
- Đây là câu hỏi quen thuộc tính thể tích của khối hộp chữ nhật, để giải quyết được câu này yêu cầu học sinh phải nắm vững công thức tính thể tích khối hộp; cách xác định góc giữa hai mặt phẳng; thiết lập mối liên hệ giữa đường cao với giả thiết đã cho của bài toán để tính chiều cao của khối hộp.
- **Câu hỏi cùng mức độ (Câu 47 đề thi TNTHPT đợt 2 – mã 102).** *Cho khối lăng trụ tam giác đều $ABC.A'B'C'$ có cạnh bên bằng $4a$, góc giữa hai mặt phẳng $(A'BC)$ và $(ABC)$ bằng $30^\circ$. Thể tích của khối lăng trụ đã cho bằng*

**A. $64\sqrt{3}a^3$.** &emsp; B. $\frac{64\sqrt{3}}{3}a^3$. &emsp; C. $\frac{64\sqrt{3}}{27}a^3$. &emsp; D. $\frac{64\sqrt{3}}{9}a^3$.

## Câu 49 (Đề thi TNTHPT đợt 1 – mã 101)

*Trong không gian $Oxyz$, cho hai điểm $A(1; -3; -4)$, $B(-2; 1; 2)$. Xét hai điểm $M$ và $N$ thay đổi thuộc mặt phẳng $(Oxy)$ sao cho $MN = 2$. Giá trị lớn nhất của $\lvert AM - BN \rvert$ bằng*

A. $3\sqrt{5}$. &emsp; B. $\sqrt{61}$. &emsp; C. $\sqrt{13}$. &emsp; D. $\sqrt{53}$.

**Lời giải.** Vì $z_A \cdot z_B = -8 < 0$ nên $A, B$ nằm khác phía so với mặt phẳng $(Oxy)$. Gọi $H, K$ lần lượt là hình chiếu vuông góc của $A, B$ trên mặt phẳng $(Oxy)$, ta tìm được $H(1; -3; 0),\ K(-2; 1; 0)$.

Gọi $A_1$ là điểm đối xứng của $A$ qua $(Oxy) \Rightarrow A_1(1; -3; 4)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-04-c49.svg' | relative_url }}" alt="Minh họa phép đối xứng qua mặt phẳng (Oxy) (Câu 49)" loading="lazy">
</figure>

Gọi $A_2$ là điểm thỏa mãn $\overrightarrow{A_1A_2} = \overrightarrow{MN}$, suy ra $A_1A_2 = 2$. Tức là, điểm $A_2$ thuộc đường tròn $(C)$ nằm trong mặt phẳng song song với $(Oxy)$ và có tâm $A_1$, bán kính $R = 2$. Khi đó:
$$\lvert AM - BN \rvert = \lvert A_1M - BN \rvert = \lvert A_2N - BN \rvert \le A_2B.$$
Dấu "$=$" xảy ra khi $N$ là giao điểm của $A_2B$ với mp$(Oxy)$ và $\lvert AM - BN \rvert = A_2B$ lớn nhất khi $\overrightarrow{A_1A_2}$ ngược hướng với $\overrightarrow{HK}$. Suy ra
$$\overrightarrow{A_1A_2} = -\frac{\lvert \overrightarrow{A_1A_2} \rvert}{\lvert \overrightarrow{HK} \rvert}\overrightarrow{HK} = \left(\frac{6}{5}; -\frac{8}{5}; 0\right).$$
Do đó: $A_2\!\left(\frac{11}{5}; -\frac{23}{5}; 4\right)$. Từ đó, ta tìm được $A_2B = \sqrt{53}$. Vậy $\max \lvert AM - BN \rvert = \sqrt{53} \Rightarrow$ **chọn D**.

**Nhận xét.**
- Đây là bài toán tìm giá trị lớn nhất của biểu thức chứa độ dài các đoạn thẳng thay đổi. Để giải quyết được bài toán này yêu cầu học sinh phải huy động được tổng hợp nhiều kiến thức như: Xác định điểm đối xứng qua mặt phẳng, kỹ năng đánh giá bất đẳng thức chứa dấu giá trị tuyệt đối; bài toán quỹ tích; xác định hình chiếu của một điểm trên một mặt phẳng; điều kiện để hai vectơ ngược hướng.
- **Câu hỏi cùng mức độ (Câu 50 đề thi TNTHPT đợt 2 – mã 102).** *Trong không gian $Oxyz$, cho mặt cầu $(S) : (x - 2)^2 + (y - 3)^2 + (z - 1)^2 = 1$. Có bao nhiêu điểm $M$ thuộc $(S)$ sao cho tiếp diện của mặt cầu $(S)$ tại điểm $M$ cắt các trục $Ox, Oy$ lần lượt tại các điểm $A(a; 0; 0),\ B(0; b; 0)$ mà $a, b$ là các số nguyên dương và $\widehat{AMB} = 90^\circ$?*

A. $4$. &emsp; B. $1$. &emsp; C. $3$. &emsp; **D. $2$.**

## Câu 50 (Đề thi TNTHPT đợt 1 – mã 101)

*Cho hàm số $y = f(x)$ có đạo hàm $f'(x) = (x - 7)(x^2 - 9),\ \forall x \in \mathbb{R}$. Có bao nhiêu giá trị nguyên dương của tham số $m$ để hàm số $g(x) = f\!\left(\lvert x^3 + 5x \rvert + m\right)$ có ít nhất $3$ điểm cực trị?*

A. $6$. &emsp; B. $7$. &emsp; C. $5$. &emsp; D. $4$.

**Lời giải.** Với mọi $x \in \mathbb{R}$ ta có:
$$g(-x) = f\!\left(\lvert -x^3 - 5x \rvert + m\right) = f\!\left(\lvert x^3 + 5x \rvert + m\right) = g(x),$$
do đó $g(x)$ là hàm số chẵn, suy ra đồ thị hàm số $y = g(x)$ nhận $Oy$ làm trục đối xứng. Do đó số điểm cực trị của hàm số $g(x)$ bằng $2a + 1$ với $a$ là số điểm cực trị dương của hàm số $g(x)$. Theo bài ra ta có $2a + 1 \ge 3 \Leftrightarrow a \ge 1$, vì vậy ta cần tìm $m$ để hàm số $g(x)$ có ít nhất một điểm cực trị dương. Với $x > 0$ thì $g(x) = f(x^3 + 5x + m)$.

Ta có: $f'(x) = 0 \Leftrightarrow x = 7,\ x = \pm 3$.
$$g'(x) = (3x^2 + 5)f'(x^3 + 5x + m),$$
$$g'(x) = 0 \Leftrightarrow \left[\begin{aligned} & x^3 + 5x + m = 7 && (1) \\ & x^3 + 5x + m = 3 && (2) \\ & x^3 + 5x + m = -3 && (3). \end{aligned}\right.$$
Đặt $u(x) = x^3 + 5x + m,\ u'(x) = 3x^2 + 5 > 0,\ \forall x \ge 0$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/532/figures/fig-04-c50-bbt.svg' | relative_url }}" alt="Bảng biến thiên của u(x) = x^3 + 5x + m trên [0, +∞)" loading="lazy">
  <figcaption>Bảng biến thiên của $u(x)$</figcaption>
</figure>

Từ bảng biến thiên ta thấy (1), (2) và (3) nếu có nghiệm $x > 0$ thì đó là nghiệm duy nhất. PT $g'(x) = 0$ có nghiệm $x > 0$ khi và chỉ khi ít nhất một trong ba phương trình (1), (2), (3) có nghiệm $x > 0$, điều này tương đương với $m < \max\{-3; 3; 7\} = 7$. Do $m$ nguyên dương nên $m \in \{1; 2; \ldots; 6\} \Rightarrow$ có $6$ giá trị của tham số $m$ thỏa mãn $\Rightarrow$ **chọn A**.

**Nhận xét.**
- Đây là câu hỏi tìm điều kiện của tham số $m$ để hàm hợp của hàm ẩn $g(x) = f\!\left(\lvert u(x) \rvert + m\right)$ có $n$ điểm cực trị. Để giải được câu hỏi này học sinh phải vận dụng tổng hợp nhiều kiến thức như: Các bước tìm điểm cực trị của hàm số; áp dụng cho hàm hợp chứa dấu giá trị tuyệt đối; tính chất của hàm số chẵn, từ đó quy về bài toán tìm điểm cực trị của hàm số $g(x) = f(x^3 + 5x + m)$ trên khoảng $(0; +\infty)$. Ngoài cách tiếp cận lời giải trên, có thể giải quyết câu hỏi này bằng phép đặt ẩn phụ và khảo sát trực tiếp hàm hợp.
- **Câu hỏi cùng mức độ (Câu 49 đề thi TNTHPT đợt 2 – mã 102).** *Cho hàm số $f(x) = x^4 - 12x^3 + 30x^2 + (3 - m)x$, với $m$ là tham số thực. Có bao nhiêu giá trị nguyên của $m$ để hàm số $g(x) = f(\lvert x \rvert)$ có đúng $7$ điểm cực trị?*

A. $25$. &emsp; **B. $27$.** &emsp; C. $26$. &emsp; D. $28$.
