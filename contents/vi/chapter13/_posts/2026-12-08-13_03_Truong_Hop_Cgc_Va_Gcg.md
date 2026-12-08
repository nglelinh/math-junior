---
layout: post
title: "Trường hợp bằng nhau c.g.c và g.c.g"
chapter: '13'
order: 3
lang: vi
categories:
- chapter13
lesson_type: required
excerpt: "Hai trường hợp bằng nhau cạnh - góc - cạnh (c.g.c) và góc - cạnh - góc (g.c.g), lưu ý về góc xen giữa và cạnh xen giữa."
---

Không cần biết đủ cả $3$ cạnh, đôi khi ta chỉ đo được $2$ cạnh và góc kẹp giữa (ví dụ khoảng cách từ bờ tới hai cột mốc và góc nhìn), hoặc $1$ cạnh đáy và $2$ góc ở hai đầu. Hai tam giác khi đó vẫn bị khoá chặt duy nhất!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- áp dụng trường hợp **cạnh – góc – cạnh (c.g.c)**, luôn kiểm tra góc phải **xen giữa** hai cạnh;
- áp dụng trường hợp **góc – cạnh – góc (g.c.g)**, luôn kiểm tra cạnh phải **kẹp giữa** hai góc;
- nhận biết vì sao trường hợp góc – góc – góc (g.g.g) không chứng minh được bằng nhau.

</div>

## Trường hợp cạnh – góc – cạnh (c.g.c)

<div class="textbook-statement" markdown="1">
**Tính chất 1 (Trường hợp c.g.c).** Nếu **hai cạnh** và **góc xen giữa** của tam giác này bằng hai cạnh và góc xen giữa của tam giác kia thì hai tam giác đó bằng nhau.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho hai đoạn thẳng $AB$ và $CD$ cắt nhau tại trung điểm $O$ của mỗi đoạn. Chứng minh $AC = BD$ và $AC \parallel BD$.

**Lời giải.** Xét $\triangle OAC$ và $\triangle OBD$ có:
- $OA = OB$ ($O$ là trung điểm $AB$),
- $\widehat{AOC} = \widehat{BOD}$ (hai góc đối đỉnh — góc xen giữa!),
- $OC = OD$ ($O$ là trung điểm $CD$).

Suy ra $\triangle OAC = \triangle OBD$ (c.g.c). Do đó $AC = BD$ (hai cạnh tương ứng) và $\widehat{OAC} = \widehat{OBD}$ (hai góc tương ứng ở vị trí so le trong) $\implies AC \parallel BD$.
</div>

## Trường hợp góc – cạnh – góc (g.c.g)

<div class="textbook-statement" markdown="1">
**Tính chất 2 (Trường hợp g.c.g).** Nếu **một cạnh** và **hai góc kề** của tam giác này bằng một cạnh và hai góc kề của tam giác kia thì hai tam giác đó bằng nhau.
</div>

## Minh hoạ: Kiểm tra các trường hợp bằng nhau của tam giác

Hãy bấm chọn từng trường hợp (`c.c.c`, `c.g.c`, `g.c.g` và `g.g.g`) để thấy điều kiện nào khoá chặt hai tam giác bằng nhau và tại sao `g.g.g` thì không:

{% include interactive-frame.html path="interactives/chapter13/triangle-congruence.html" title="Minh hoạ: Các trường hợp bằng nhau của tam giác" description="So sánh trực quan c.c.c, c.g.c, g.c.g với g.g.g." height="320px" %}

## Bài tập

**Bài tập 1 (Nhận biết).** Để chứng minh $\triangle ABC = \triangle DEF$ theo trường hợp **c.g.c**, biết $AB = DE$ và $AC = DF$, ta cần thêm điều kiện góc nào bằng nhau?

<details>
<summary>Đáp án</summary>

Cần thêm **góc xen giữa** hai cạnh đó: $\widehat{A} = \widehat{D}$.

</details>

**Bài tập 2 (Thông hiểu).** Cho góc $\widehat{xOy}$ có tia phân giác $Oz$. Trên $Ox$ lấy $A$, trên $Oy$ lấy $B$ sao cho $OA = OB$. Lấy điểm $M$ thuộc $Oz$ ($M \neq O$). Chứng minh $\triangle OAM = \triangle OBM$ và $MA = MB$.

<details>
<summary>Đáp án</summary>

Xét $\triangle OAM$ và $\triangle OBM$ có: $OA = OB$ (GT), $\widehat{AOM} = \widehat{BOM}$ ($Oz$ là tia phân giác), $OM$ là cạnh chung.
Suy ra $\triangle OAM = \triangle OBM$ (c.g.c), suy ra $MA = MB$.

</details>

**Bài tập 3 (Vận dụng).** Cho $\triangle ABC$, $M$ là trung điểm của $BC$. Đường thẳng qua $B$ song song với $AC$ cắt tia $AM$ tại $D$. Chứng minh $\triangle AMC = \triangle DMB$ và $B$ là một đầu mút của đoạn $BD = AC$.

<details>
<summary>Đáp án</summary>

Vì $BD \parallel AC$ nên $\widehat{C} = \widehat{MBD}$ (so le trong).
Xét $\triangle AMC$ và $\triangle DMB$ có: $\widehat{C} = \widehat{MBD}$, $MC = MB$ ($M$ là trung điểm $BC$), $\widehat{AMC} = \widehat{DMB}$ (đối đỉnh).
Suy ra $\triangle AMC = \triangle DMB$ (g.c.g), suy ra $AC = BD$ (hai cạnh tương ứng).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **c.g.c:** góc phải **nằm giữa** hai cạnh.
- **g.c.g:** cạnh phải **nằm giữa** hai góc kề.
- Hai tam giác có ba góc bằng nhau (**g.g.g**) không nhất thiết bằng nhau!
</div>
