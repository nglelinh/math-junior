---
layout: thtt_article
title: "Câu lạc bộ: Thơ và Toán — Sửa thơ và giải toán — Sai lầm ở đâu?"
slug: "12-cau-lac-bo"
section: "Câu lạc bộ"
author: "CLB, L.T.N, Kihivi, Lê Thị Thơm"
issue: 284
month: "02"
year: 2001
magazine_pages: "24 & 23"
pages: "24 & 23"
lang: vi
permalink: /thtt/284/12-cau-lac-bo/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/284/photos/banner-clb.webp' | relative_url }}" alt="Chuyên mục Câu lạc bộ">
</figure>

## Thơ và Toán

Nhiều bạn đọc như Nguyễn Văn Thích (Vĩnh Phúc), Nguyễn Xuân Khánh (Hà Tây), Nguyễn Thạc Dũng (ĐHKHTN–ĐHQG Hà Nội) đã phát hiện ra bài thơ giúp ghi nhớ các chữ số đầu tiên của số $\pi$ (đếm số chữ cái của từng tiếng) và còn sáng tác thêm các bài thơ tương tự:

**Lời báo** *(Nguyễn Thạc Dũng)*:
> *Vui a! Toán ở bên – ta*  
> *Dân nghiền mê thưởng hương hoa mỗi – kỳ*  
> *Toán – gieo hương – khắp miền – quê*  
> *Từng – trang báo đã đem nghề – Toán trao*  
> *Trường kì nguyện gắng tầm cao*  
> *Đồng – hành, tri kỉ bên – nhau tháng – ngày*

**Cảm tác** *(Nguyễn Văn Thích)*:
> *Lão Ô thẹn ý Cao – xa*  
> *Cẩm – thương Pi nguyện mặn – mà nối ngang*  
> *Ngưu – Lang thổn – thức rộn – ràng*  
> *Trập – trùng gợi số lại vang – vọng tình*  
> *Nghinh cụ Nguyễn Thái bên anh*  
> *Muôn – ngàn hoa rộ học – hành thông – minh*

*C.L.B*

## Sửa thơ và giải toán

Tết vừa qua có một nhóm bạn ăn bánh chưng, tức cảnh làm thơ gửi CLB:

> *7 người xơi 4 bánh chưng*  
> *Cắt đúng 1 nhát chia từng người ăn*  
> *Không người nào phải băn khoăn*  
> *Nhỏ to nhưng số miếng bằng nhau thôi*

Các bạn hãy cho biết:
1) Bài thơ trên có bị CLB in nhầm vị trí các con số nào không?
2) Các bạn ấy đã cắt bánh chưng như thế nào?

*L.T.N*

## Sai lầm ở đâu? — Bài toán hay, lời giải sai?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/284/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Mục Sai lầm ở đâu?">
</figure>

Hầu hết các bạn đọc gửi bài về đều chỉ ra: nếu có điểm $M$ nằm ngoài đoạn $BC$ về một phía thì không thể có vị trí thứ hai nằm ngoài về phía kia, vì khi đó đỉnh $A$ và hai điểm $M$ sẽ thẳng hàng. Đặc biệt khi $\triangle ABC$ cân tại $A$ thì không có điểm $M$ nào ngoài đoạn $BC$ thỏa mãn, còn trong đoạn $BC$ có $2$ vị trí của $M$.

Dùng phương tích từ $M$ đến đường tròn ngoại tiếp $(C)$ của $\triangle ABC$:
- Nếu $M$ nằm ngoài đoạn $BC$ thì $M$ là giao của tiếp tuyến tại $A$ của $(C)$ với $BC$.
- Nếu $M$ nằm trong đoạn $BC$ thì $M$ là giao của đường tròn đường kính $OA$ ($O$ là tâm $(C)$) với $BC$.

Như vậy: nếu $\triangle ABC$ cân tại $A$ thì có $2$ vị trí của $M$; nếu $\triangle ABC$ không cân tại $A$ thì có $3$ vị trí của $M$ thỏa mãn.

*KIHIVI*

## Một bài, HAI lời giải, HAI đáp số trong MỘT cuốn sách

Trong cuốn sách *Giới thiệu đề thi tuyển sinh năm học 2000–2001* có câu Va (Học viện Kĩ thuật Quân sự) và câu II (Đại học Cảnh sát nhân dân) cùng đề bài: *Tìm $m$ để hệ*
$$\begin{cases}
xy + x + y = m + 2 \\
x^2 y + y^2 x = m + 1
\end{cases}$$
*có nghiệm duy nhất.* Tác giả sách đưa ra hai lời giải với hai đáp số khác nhau:

**Lời giải câu Va:** Điều kiện cần: nếu $(x_0, y_0)$ là nghiệm thì $(y_0, x_0)$ cũng là nghiệm $\implies$ nghiệm duy nhất phải có $x_0 = y_0$. Suy ra $x_0^2 + 2x_0 = m + 2$ và $2x_0^3 = m + 1 \implies m \in \left\{1;\; -3;\; -\dfrac{3}{4}\right\}$. Thử lại:
- $m = 1 \implies x = y = 1$ (duy nhất);
- $m = -3 \implies$ hệ có $3$ nghiệm $(-1, -1), (-1, 2), (2, -1)$ (loại);
- $m = -\dfrac{3}{4} \implies$ hệ có nghiệm duy nhất $x = y = -\dfrac{3}{4}$.

*Đáp số câu Va:* $m = 1$, $m = -\dfrac{3}{4}$.

**Lời giải câu II:** Đưa hệ về $\begin{cases} (x + y) + xy = m + 2 \\ xy(x + y) = m + 1 \end{cases} \iff \begin{cases} x + y = 1 \\ xy = m \end{cases}$ hoặc $\begin{cases} x + y = m \\ xy = 1. \end{cases}$

Nghĩa là $x, y$ là hai nghiệm của $t^2 - t + m = 0$ (1) hoặc $t^2 - mt + 1 = 0$ (2). Hệ có nghiệm duy nhất khi:
- (1) có $\Delta_1 = 1 - 4m = 0$ và (2) có $\Delta_2 = m^2 - 4 < 0 \iff m = \dfrac{1}{4}$;
- hoặc $\Delta_2 = 0$ và $\Delta_1 < 0 \iff m = 2$;
- hoặc cả hai cùng có nghiệm kép trùng nhau (không xảy ra).

*Đáp số câu II:* $m = 2$, $m = \dfrac{1}{4}$.

Các bạn hãy cho biết lời giải nào sai, lời giải nào đúng? Nếu sai thì sai ở chỗ nào?

*Lê Thị Thơm (12G, THPT Hoằng Hóa II – Thanh Hóa)*
