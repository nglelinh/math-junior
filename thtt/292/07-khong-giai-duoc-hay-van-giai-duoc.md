---
layout: thtt_article
title: "Không giải được hay vẫn giải được"
slug: "07-khong-giai-duoc-hay-van-giai-duoc"
section: "Diễn đàn dạy và học toán"
author: "Trần Xuân Uy (GV THCS Trần Đăng Ninh, Nam Định)"
issue: 292
month: "10"
year: 2001
magazine_pages: "10"
pages: "10"
lang: vi
permalink: /thtt/292/07-khong-giai-duoc-hay-van-giai-duoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/292/photos/banner-dien-dan-day-va-hoc-toan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy và học toán">
</figure>

Trong SGK Hình 9 (1995) có bài tập 2 trang 79:

*"Cho tứ giác $ABCD$ và điểm $S$ nằm ngoài $\text{mp}(ABCD)$, gọi $A', B', C', D'$ lần lượt là trung điểm của $SA, SB, SC, SD$. Chứng minh hai mặt phẳng $(ABCD)$ và $(A'B'C'D')$ song song với nhau."*

Xin dẫn ra $3$ lời giải trong các sách bài tập:

1. **Lời giải của sách *"Giải toán Hình học 9"* – NXB Giáo dục – 1995:** Trong $\text{mp}(SAB)$, $A'B'$ là đường trung bình của $\triangle SAB$, do đó $A'B' \parallel AB \implies A'B' \parallel (ABCD)$, tương tự $B'C' \parallel BC \implies B'C' \parallel (ABCD)$. $(A'B'C'D')$ chứa hai đường thẳng $A'B'$ và $B'C'$ cùng song song với $(ABCD)$ mà $A'B'$ cắt $B'C'$ suy ra $(A'B'C'D') \parallel (ABCD)$.
2. **Lời giải của sách *"Giải bài tập Hình học 9"* – NXB Đồng Nai – 1995:** Nối hai đường chéo $A'C'$ và $B'D'$ của tứ giác $A'B'C'D'$, chúng cắt nhau (theo tính chất đường chéo của tứ giác)...
3. **Lời giải của sách *"Giải bài tập Hình học 9"* – NXB Giáo dục – 1997:** Vì $A', B', C'$ là trung điểm của $SA, SB, SC$ nên $A'B' \parallel AB$, $A'C' \parallel AC$ do đó $A'B'$ và $A'C'$ nằm trong $\text{mp}(P) \parallel (ABCD)$, tương tự $A'D' \parallel AD$, $A'C' \parallel AC$ nên $A'D'$ và $A'C'$ nằm trong $\text{mp}(P') \parallel (ABCD)$, mà $(P)$ và $(P')$ có giao tuyến $A'C'$ nên $(P) \equiv (P')$ hay $A', B', C', D'$ nằm trên cùng một mặt phẳng. Do đó $(A'B'C'D') \parallel (ABCD)$.

### Ý kiến bình luận

Tính chặt chẽ, lập luận có căn cứ là một vẻ đẹp của Toán học. Các lời giải (1), (2) mặc nhiên xem $4$ điểm $A', B', C', D'$ đã đồng phẳng; lời giải (3) sử dụng một mệnh đề không có ở Hình học 9. Sau đó, sách Hình 9 đã sửa *"tứ giác $ABCD$"* thành *"hình thang $ABCD$"*, phải chăng vì bài toán không giải được với chỉ các kiến thức đã có ở lớp 9?

Trong bài viết này, xin nêu ra $2$ cách giải bài toán nói trên (khi $ABCD$ là tứ giác) với các kiến thức ở trường THCS.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/292/figures/fig-292-05-hinh-chop-abcd.svg' | relative_url }}" alt="Hình chóp SABCD với tứ giác trung điểm A'B'C'D'">
  <figcaption>Hình chóp $SABCD$ và các trung điểm $A', B', C', D'$</figcaption>
</figure>

**Cách 1.** Gọi giao điểm của $AC$ và $BD$ là $O$. Trong $\text{mp}(SAC)$, $A'C'$ là đường trung bình của $\triangle SAC \implies A'C' \parallel AC$, do đó $A'C' \parallel (ABCD)$. Trong $\triangle SAC$, gọi giao điểm của $A'C'$ và $SO$ là $O'$ thì $O'$ là trung điểm của $SO$, nghĩa là $A'C'$ đi qua trung điểm $O'$ của $SO$.

Chứng minh tương tự được $B'D' \parallel (ABCD)$ và $B'D'$ đi qua $O'$. $A'C'$ và $B'D'$ cắt nhau tại $O'$ xác định $\text{mp}(A'B'C'D')$, suy ra $(A'B'C'D') \parallel (ABCD)$.

**Cách 2.** Ba điểm $A', B', C'$ không thẳng hàng xác định $\text{mp}(A'B'C')$, mặt phẳng này cắt $SD$ tại $D_1$. Trong $\text{mp}(SAB)$, $A'B'$ là đường trung bình của $\triangle SAB \implies A'B' \parallel AB$ do đó $A'B' \parallel (ABCD)$. Tương tự $B'C' \parallel BC \implies B'C' \parallel (ABCD)$, mà $A'B'$, $B'C'$ giao nhau tại $B'$, suy ra $(A'B'C'D_1) \parallel (ABCD)$.

Hai mặt phẳng $(A'B'C'D_1)$, $(ABCD)$ song song bị $\text{mp}(SCD)$ cắt theo hai giao tuyến lần lượt là $C'D_1, CD \implies C'D_1 \parallel CD \implies D_1$ là trung điểm của $SD$.

$D'$ cũng là trung điểm của $SD$ nên $D' \equiv D_1$, vậy $(A'B'C'D') \parallel (ABCD)$.

Mong nhận được ý kiến trao đổi thêm của các bạn.
