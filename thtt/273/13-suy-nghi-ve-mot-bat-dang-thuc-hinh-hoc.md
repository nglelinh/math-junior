---
layout: thtt_article
title: "Suy nghĩ về một bất đẳng thức hình học"
slug: "13-suy-nghi-ve-mot-bat-dang-thuc-hinh-hoc"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Nguyễn Minh Hà (Hà Nội)"
issue: 273
month: "03"
year: 2000
magazine_pages: "22–23"
pages: "22–23"
lang: vi
permalink: /thtt/273/13-suy-nghi-ve-mot-bat-dang-thuc-hinh-hoc/
---

Trong cuốn *"Tuyển tập 340 bài toán hình học không gian"* của I.F. Sharygin có một bài toán hay.

## Bài toán 1

Trong không gian cho ba véctơ $\vec{x}_1, \vec{x}_2, \vec{x}_3$. Chứng minh rằng:
$$\sum_{1 \le i < j \le 3} |\vec{x}_i + \vec{x}_j| \le \left|\sum_{1 \le i \le 3} \vec{x}_i\right| + \sum_{1 \le i \le 3} |\vec{x}_i|. \quad (*)$$

Bất đẳng thức trên đã được chứng minh chi tiết trên báo THTT số 163 (5/1988) nhưng chỉ nêu $3$ trường hợp xảy ra đẳng thức. Có thể xem chứng minh ở Bài toán 5.

Đẳng thức xảy ra khi và chỉ khi có một trong bốn trường hợp sau xảy ra:
- a) $\displaystyle \sum_{1 \le i \le 3} \vec{x}_i = \vec{0}$;
- b) Một trong ba véctơ $\vec{x}_1, \vec{x}_2, \vec{x}_3$ bằng $\vec{0}$;
- c) Ba véctơ $\vec{x}_1, \vec{x}_2, \vec{x}_3$ cùng hướng;
- d) Hai trong ba véctơ $\vec{x}_1, \vec{x}_2, \vec{x}_3$ cùng hướng. Véctơ còn lại ngược hướng với hai véctơ trên và độ dài của nó lớn hơn độ dài của tổng hai véctơ đó.

Bất đẳng thức $(*)$ có nhiều hệ quả và phát triển hay. Hệ quả đầu tiên của nó là:

## Bài toán 2 *(Dự tuyển thi toán quốc tế năm 1987 – đề của Pháp)*

Cho hình hộp $ABCD.EFGH$. Chứng minh rằng:
$$AF + AH + AC < AG + AB + AD + AE.$$

Để giải Bài toán 2, ta đặt $\overrightarrow{AB} = \vec{x}_1$; $\overrightarrow{AD} = \vec{x}_2$; $\overrightarrow{AE} = \vec{x}_3$. Sau đó áp dụng bất đẳng thức $(*)$.

Hệ quả khác của $(*)$ là:

## Bài toán 3

Cho tứ diện $ABCD$. Gọi $I, J$ là trung điểm của $AC, BD$. Chứng minh rằng:
$$AC + BD + 2IJ < AB + BC + CD + DA.$$

Để giải Bài toán 3, ta đặt $\overrightarrow{AB} = \vec{x}_1$; $\overrightarrow{BC} = \vec{x}_2$; $\overrightarrow{CD} = \vec{x}_3$. Sau đó lại áp dụng bất đẳng thức $(*)$.

Trường hợp đặc biệt, khi thay tứ diện $ABCD$ bởi tứ giác $ABCD$, Bài toán 3 có một lời giải sơ cấp. Thật vậy, gọi $M, N, P, Q$ theo thứ tự là trung điểm của $AB, CD, AD, BC$. Ta thấy $MN, PQ, IJ$ đồng quy tại trung điểm mỗi đường. Vì vậy chỉ có thể xảy ra một trong bốn trường hợp sau:
- $IJPN$ và $IJMQ$ là các tứ giác lồi;
- $JIPN$ và $JIMQ$ là các tứ giác lồi;
- $IJPM$ và $IJNQ$ là các tứ giác lồi;
- $JIPM$ và $JINQ$ là các tứ giác lồi.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/273/figures/fig-13-tu-giac-h1.svg' | relative_url }}" alt="Hình 1 — Tứ giác ABCD và các trung điểm M, N, P, Q, I, J">
  <figcaption>Hình 1</figcaption>
</figure>

Ta chỉ cần giải bài toán trong trường hợp thứ nhất (h.1). Còn các trường hợp còn lại được giải quyết tương tự.

Xét hai tứ giác lồi $IJPN, IJMQ$ ta có:
$$\begin{cases}PN + IJ < JN + IP \\ QM + IJ < IM + JQ.\end{cases}$$
Cộng theo từng vế hai BĐT trên được:
$$AC + 2IJ < BC + CD. \quad (1)$$
Mặt khác:
$$BD < AB + DA. \quad (2)$$
Từ $(1)$ và $(2)$ ta có:
$$AC + BD + 2IJ < AB + BC + CD + DA.$$

Hệ quả tiếp theo của $(*)$ khá sâu sắc:

## Bài toán 4

Cho tam giác $ABC$, trọng tâm $G$, $M$ là một điểm bất kì, $N$ là điểm thỏa mãn $\overrightarrow{MN} = 3\overrightarrow{MG}$. Chứng minh rằng:
$$NA + NB + NC \le MN + MA + MB + MC.$$

Để giải Bài toán 4, ta đặt $\overrightarrow{MA} = \vec{x}_1$; $\overrightarrow{MB} = \vec{x}_2$; $\overrightarrow{MC} = \vec{x}_3$. Dễ thấy:
$$\overrightarrow{AN} = \vec{x}_2 + \vec{x}_3; \quad \overrightarrow{BN} = \vec{x}_3 + \vec{x}_1; \quad \overrightarrow{CN} = \vec{x}_1 + \vec{x}_2; \quad \overrightarrow{MN} = \vec{x}_1 + \vec{x}_2 + \vec{x}_3.$$

Áp dụng $(*)$, ta có điều phải chứng minh. Chú ý rằng đẳng thức xảy ra khi và chỉ khi $M$ trùng với một trong $4$ điểm $A, B, C, G$.

Bất đẳng thức sau là sự phát triển của $(*)$ từ trường hợp ba véctơ sang trường hợp bốn véctơ:

## Bài toán 5

Cho bốn véctơ $\vec{x}_1, \vec{x}_2, \vec{x}_3, \vec{x}_4$. Chứng minh rằng:
$$\sum_{1 \le i < j < k \le 4} |\vec{x}_i + \vec{x}_j + \vec{x}_k| \le 2\left|\sum_{1 \le i \le 4} \vec{x}_i\right| + \sum_{1 \le i \le 4} |\vec{x}_i|. \quad (**)$$

**Chứng minh.** Ta có:
$$\begin{aligned}
\left(\sum_{1 \le i \le 4} |\vec{x}_i| + \left|\sum_{1 \le i \le 4} \vec{x}_i\right|\right)\left(\sum_{1 \le i \le 4} |\vec{x}_i| - \left|\sum_{1 \le i \le 4} \vec{x}_i\right|\right)
&= \left(\sum_{1 \le i \le 4} |\vec{x}_i|\right)^2 - \left|\sum_{1 \le i \le 4} \vec{x}_i\right|^2 \\
&= 2\sum_{1 \le i < j \le 4}\big(|\vec{x}_i||\vec{x}_j| - \vec{x}_i \cdot \vec{x}_j\big) \\
&= \frac{1}{2}\sum_{1 \le i < j < k \le 4}\Big((|\vec{x}_i| + |\vec{x}_j| + |\vec{x}_k|)^2 - |\vec{x}_i + \vec{x}_j + \vec{x}_k|^2\Big) \\
&= \frac{1}{2}\sum_{1 \le i < j < k \le 4}\big(|\vec{x}_i| + |\vec{x}_j| + |\vec{x}_k| + |\vec{x}_i + \vec{x}_j + \vec{x}_k|\big) \\
&\qquad \times \big(|\vec{x}_i| + |\vec{x}_j| + |\vec{x}_k| - |\vec{x}_i + \vec{x}_j + \vec{x}_k|\big). \quad (3)
\end{aligned}$$

Mặt khác với $1 \le i < j < k \le 4$ có:
$$|\vec{x}_i| + |\vec{x}_j| + |\vec{x}_k| + |\vec{x}_i + \vec{x}_j + \vec{x}_k| \le \sum_{1 \le i \le 4} |\vec{x}_i| + \left|\sum_{1 \le i \le 4} \vec{x}_i\right|,$$
$$|\vec{x}_i| + |\vec{x}_j| + |\vec{x}_k| - |\vec{x}_i + \vec{x}_j + \vec{x}_k| \ge 0. \quad (4)$$

Từ $(3)$ và $(4)$ suy ra:
$$\left(\sum_{1 \le i \le 4} |\vec{x}_i| + \left|\sum_{1 \le i \le 4} \vec{x}_i\right|\right)\left(\sum_{1 \le i \le 4} |\vec{x}_i| - \left|\sum_{1 \le i \le 4} \vec{x}_i\right|\right) \le \frac{1}{2}\left(\sum_{1 \le i \le 4} |\vec{x}_i| + \left|\sum_{1 \le i \le 4} \vec{x}_i\right|\right)\left(3\sum_{1 \le i \le 4} |\vec{x}_i| - \sum_{1 \le i < j < k \le 4} |\vec{x}_i + \vec{x}_j + \vec{x}_k|\right)$$
$$\Rightarrow 2\sum_{1 \le i \le 4} |\vec{x}_i| - 2\left|\sum_{1 \le i \le 4} \vec{x}_i\right| \le 3\sum_{1 \le i \le 4} |\vec{x}_i| - \sum_{1 \le i < j < k \le 4} |\vec{x}_i + \vec{x}_j + \vec{x}_k|$$
$$\Rightarrow \sum_{1 \le i < j < k \le 4} |\vec{x}_i + \vec{x}_j + \vec{x}_k| \le 2\left|\sum_{1 \le i \le 4} \vec{x}_i\right| + \sum_{1 \le i \le 4} |\vec{x}_i|.$$

Đẳng thức xảy ra khi và chỉ khi một trong ba trường hợp sau xảy ra:
- $\displaystyle \sum_{1 \le i \le 4} \vec{x}_i = \vec{0}$;
- Bốn véctơ $\vec{x}_1, \vec{x}_2, \vec{x}_3, \vec{x}_4$ cùng hướng;
- Ba trong bốn véctơ $\vec{x}_1, \vec{x}_2, \vec{x}_3, \vec{x}_4$ cùng hướng. Véctơ còn lại ngược hướng với ba véctơ đó và độ dài của nó lớn hơn độ dài của tổng ba véctơ đó.

Việc kiểm tra chi tiết xin dành cho bạn đọc.

Kết quả sau là hệ quả trực tiếp của $(**)$:

## Bài toán 6

Cho tứ diện $ABCD$, trọng tâm $G$. $M$ là một điểm bất kì. $N$ là điểm thỏa mãn $\overrightarrow{MN} = 4\overrightarrow{MG}$. Chứng minh rằng:
$$NA + NB + NC + ND \le 2MN + MA + MB + MC + MD.$$

Cũng giống như trường hợp Bài toán 4, để giải Bài toán 6, ta đặt $\overrightarrow{MA} = \vec{x}_1$, $\overrightarrow{MB} = \vec{x}_2$, $\overrightarrow{MC} = \vec{x}_3$, $\overrightarrow{MD} = \vec{x}_4$. Sau đó sử dụng $(**)$. Đẳng thức xảy ra khi và chỉ khi $M \equiv G$.

Bài toán 6 chính là bài T10/267 THTT (3/1999). Lời giải vừa nêu là lời giải chuẩn của nó. Do sơ suất, tác giả bài báo này đã giới thiệu với bạn đọc một lời giải có chỗ không chuẩn như sau:
$$AN - AM = \frac{2\overrightarrow{AO} \cdot \overrightarrow{MN}}{AN + AM} \Rightarrow AN - AM \le \frac{2\overrightarrow{AO} \cdot \overrightarrow{MN}}{MN}.$$
Suy luận trên chỉ đúng nếu $\overrightarrow{AO} \cdot \overrightarrow{MN} \ge 0$. Tác giả chân thành xin lỗi bạn đọc vì sơ suất này.

Bất đẳng thức $(*)$ còn nhiều hướng phát triển khác nữa. Tuy nhiên, do khuôn khổ bài báo có hạn xin tạm dừng tại đây. Cuối cùng, xin giới thiệu với bạn đọc hai bài toán xem như là bài tập sau khi đọc bài báo này.

## Bài toán 7

Cho bốn véctơ $\vec{x}_1, \vec{x}_2, \vec{x}_3, \vec{x}_4$. Chứng minh rằng:
$$\sum_{1 \le i < j \le 4} |\vec{x}_i + \vec{x}_j| \le \left|\sum_{1 \le i \le 4} \vec{x}_i\right| + 2\sum_{1 \le i \le 4} |\vec{x}_i|.$$

## Bài toán 8

Cho tứ diện $ABCD$, trọng tâm $G$. Gọi $X, Y, Z, T, U, V$ là trung điểm của các cạnh. $M$ là điểm bất kì. Chứng minh rằng:
$$MX + MY + MZ + MT + MU + MV < 2MG + MA + MB + MC + MD.$$

## Đón đọc Toán học & Tuổi trẻ số 274 (4/2000)

- Các bạn sẽ được "nghe" GS.TS Nguyễn Duy Tiến nói chuyện về *"Toán học thế kỉ 21"*, câu chuyện này đã được nói ở cuộc Giao lưu ngày 26 tháng 2 vừa qua và bị ngắt nhiều lần bởi những tràng vỗ tay của các bạn trẻ.
- *Lời giải mới cho một bài toán của Jack Garfunkel* hay là sự trở lại của chuyên mục *Bạn đọc tìm tòi*.
- *Phương pháp cân bằng bậc* sẽ giúp các bạn chứng minh bất đẳng thức trong các kì thi vào Đại học.
- Đề thi tuyển sinh môn Toán của Học viện Quan hệ Quốc tế năm 1999.
- Đề thi vào lớp 10 PT năng khiếu ĐHQG TP Hồ Chí Minh.
- Các chuyên mục thường xuyên với những thông tin thú vị, hấp dẫn và bổ ích. — *TH&TT*
